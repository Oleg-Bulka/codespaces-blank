import os
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from pathlib import Path
from dotenv import load_dotenv
from .db import init_db, SessionLocal, Item, User
from .utils import get_weather_sync, analyze_image_with_vision_sync
import openai

load_dotenv()
OPENAI_KEY = os.environ.get('OPENAI_API_KEY')
openai.api_key = OPENAI_KEY

MEDIA_ROOT = Path(os.environ.get('MEDIA_ROOT', './media'))
MEDIA_ROOT.mkdir(parents=True, exist_ok=True)

app = FastAPI(title='OutfitMe API')
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_methods=['*'], allow_headers=['*'])



class ItemOut(BaseModel):
    id: int
    owner_id: int
    category: str
    style: str = None
    image_front: str = None
    image_back: str = None
    description: str = None
    thermo_min: int = None
    thermo_max: int = None

    class Config:
        orm_mode = True

@app.on_event('startup')
def startup():
    init_db()

@app.get('/api/ping')
def ping():
    return {'ok': True}

@app.get('/api/weather')
def weather(city: str):
    try:
        w = get_weather_sync(city)
        return w
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post('/api/items', response_model=ItemOut)
async def add_item(owner_tg_id: int = Form(...), category: str = Form(...), style: str = Form(None), thermo_min: int = Form(None), thermo_max: int = Form(None), front: UploadFile = File(...), back: UploadFile = File(...)):
    owner_dir = MEDIA_ROOT / str(owner_tg_id)
    owner_dir.mkdir(parents=True, exist_ok=True)
    front_path = owner_dir / f'front_{front.filename}'
    back_path = owner_dir / f'back_{back.filename}'
    with open(front_path, 'wb') as f:
        f.write(await front.read())
    with open(back_path, 'wb') as f:
        f.write(await back.read())
    analysis = analyze_image_with_vision_sync(str(front_path))
    desc = ', '.join(analysis.get('labels', [])[:6])
    db = SessionLocal()
    user = db.query(User).filter(User.tg_id == owner_tg_id).first()
    if not user:
        user = User(tg_id=owner_tg_id)
        db.add(user); db.commit(); db.refresh(user)
    item = Item(owner_id=user.id, category=category, style=style, image_front=str(front_path), image_back=str(back_path), description=desc, thermo_min=thermo_min, thermo_max=thermo_max, meta={})
    db.add(item); db.commit(); db.refresh(item)
    return item

@app.get('/api/items', response_model=List[ItemOut])
def list_items(owner_tg_id: int):
    db = SessionLocal()
    user = db.query(User).filter(User.tg_id == owner_tg_id).first()
    if not user:
        return []
    items = db.query(Item).filter(Item.owner_id == user.id).all()
    return items

class ChatRequest(BaseModel):
    owner_tg_id: int
    prompt: str
    desired_style: str = None

@app.post('/api/chat')
def chat(req: ChatRequest):
    db = SessionLocal()
    user = db.query(User).filter(User.tg_id == req.owner_tg_id).first()
    city = user.city if user else None
    weather = None

    if city:
        try:
            weather = get_weather_sync(city)
        except Exception:
            weather = None

    items = []
    if user:
        items_db = db.query(Item).filter(Item.owner_id == user.id).all()
        for it in items_db:
            if it.thermo_min is not None and weather and weather.get('temp') is not None:
                if not (it.thermo_min <= weather['temp'] <= it.thermo_max):
                    continue
            if req.desired_style and it.style and it.style.lower() != req.desired_style.lower():
                continue
            items.append({'category': it.category, 'style': it.style, 'description': it.description})

    prompt = f"Пользователь: {user.name if user else 'Пользователь'}. Город: {city}. Погода: {weather}.\nДоступные вещи:\n"
    for i in items[:50]:
        prompt += f"- {i.get('category')} | стиль: {i.get('style')} | {i.get('description')}\n"
    prompt += (
        "Задача: Подбери согласованный образ, учитывая стиль (если указан). "
        "Дай 3 кратких пункта: 1) Полный образ, 2) Обоснование, 3) Совет по погоде."
    )

    # ✅ Новый блок с вызовом старого openai SDK
    api_key = os.environ.get('OPENAI_API_KEY')
    if api_key and api_key.startswith("sk-") and len(api_key) > 20:
        try:
            openai.api_key = api_key
            resp = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",  # или gpt-4 если доступен
                messages=[{"role": "user", "content": prompt}],
                max_tokens=400,
            )
            answer = resp["choices"][0]["message"]["content"]
        except Exception as e:
            answer = f"Ошибка OpenAI API: {e}"
    else:
        answer = "OpenAI ключ не настроен. Вот локальный ответ: " + prompt[:400]

    return {"answer": answer}

