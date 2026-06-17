import os
from fastapi import FastAPI, Request
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import Update

# Импорты твоего бэкенда
from backend.routers import users

# Импорты твоего бота
from bot_telegram.config import BOT_TOKEN
from bot_telegram.handlers import start, registration, profile, cancel

app = FastAPI(title="BadTripper API")

# Подключаем роутеры FastAPI
app.include_router(users.router)

# --- ИНИЦИАЛИЗАЦИЯ БОТА И ВЕБХУКОВ ---
WEBHOOK_PATH = "/webhook"
# Render сам подставит сюда адрес твоего приложения (напр. https://badtripper.onrender.com)
BASE_URL = os.getenv("RENDER_EXTERNAL_URL", "")

# Создаем бота и диспетчер прямо внутри FastAPI
bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)
dp = Dispatcher()

# Подключаем роутеры Телеграм-бота
dp.include_router(start.router)
dp.include_router(registration.router)
dp.include_router(profile.router)
dp.include_router(cancel.router)

@app.on_event("startup")
async def on_startup():
    # Эта логика сработает при запуске сервера на Render
    if BASE_URL:
        webhook_url = f"{BASE_URL}{WEBHOOK_PATH}"
        await bot.set_webhook(url=webhook_url)
        print(f"✅ Вебхук успешно установлен: {webhook_url}")
    else:
        print("⚠️ BASE_URL не найден. Вебхук не установлен (возможно, запуск на локалке).")

@app.on_event("shutdown")
async def on_shutdown():
    # Корректно закрываем сессию бота при остановке сервера
    await bot.session.close()

@app.post(WEBHOOK_PATH)
async def telegram_webhook(request: Request):
    # Сюда Телеграм будет присылать все сообщения
    update_data = await request.json()
    update = Update(**update_data)
    await dp.feed_update(bot, update)
    return {"status": "ok"}

# --- БАЗОВЫЕ ЭНДПОИНТЫ ---

@app.get("/")
async def root():
    return {"message": "FastAPI is working and Webhook is ready"}