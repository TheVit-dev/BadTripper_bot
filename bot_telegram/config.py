import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
FASTAPI_URL = os.getenv("FASTAPI_URL", "http://127.0.0.1:8000")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не установлен в .env файле")