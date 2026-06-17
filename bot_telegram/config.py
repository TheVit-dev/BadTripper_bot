import os
from dotenv import load_dotenv

load_dotenv()

# Твой токен бота
BOT_TOKEN = os.getenv("BOT_TOKEN", "ТВОЙ_ТОКЕН_ДЛЯ_ЛОКАЛКИ")

# Render автоматически передает переменную окружения PORT. 
# Если ее нет (запуск на твоем компе), берем дефолтный 8000.
PORT = os.getenv("PORT", "8000")

# Формируем динамический URL. 
# Бот и FastAPI крутятся в одном контейнере, поэтому 127.0.0.1 работает идеально!
FASTAPI_URL = f"http://127.0.0.1:{PORT}"