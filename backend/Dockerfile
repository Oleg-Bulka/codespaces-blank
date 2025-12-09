FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt ./

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONUNBUFFERED=1

# Запуск FastAPI и бота в одном контейнере можно через shell-скрипт
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port 8000 & python bot/main.py"]
