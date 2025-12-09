import os
import logging
import asyncio
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types
from aiogram.types import ParseMode

# Установим PYTHONPATH, если запускаем скрипт напрямую
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.db import SessionLocal, User

# Загрузка переменных окружения
load_dotenv()
TG_BOT_TOKEN = os.environ.get("TG_BOT_TOKEN")

if not TG_BOT_TOKEN:
    raise ValueError("Не задан TG_BOT_TOKEN в .env!")

# Настройка логирования
logging.basicConfig(level=logging.INFO)

# Создаём бота и диспетчер
bot = Bot(token=TG_BOT_TOKEN, parse_mode=ParseMode.HTML)
dp = Dispatcher(bot)

# Команда /start
@dp.message_handler(commands=["start"])
async def start_cmd(msg: types.Message):
    db = SessionLocal()
    user = db.query(User).filter(User.tg_id == msg.from_user.id).first()
    if not user:
        user = User(tg_id=msg.from_user.id)
        db.add(user)
        db.commit()
        db.refresh(user)
    await msg.answer(
        "Привет! Открой мини-приложение OutfitMe "
        "(кнопка в профиле бота или ссылка)."
    )

# Обработка всех остальных сообщений
@dp.message_handler()
async def echo(msg: types.Message):
    await msg.answer(
        "Я бот OutfitMe — открой WebApp для удобного управления гардеробом."
    )

# Основная точка входа
if __name__ == "__main__":
    # Создаём новый event loop для текущего потока
    asyncio.set_event_loop(asyncio.new_event_loop())
    from aiogram import executor
    executor.start_polling(dp, skip_updates=True)
