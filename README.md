# 🏍️ BadTripper — трекер для байкеров

---

## 🇷🇺 Русский

### Описание

**BadTripper** — это веб-карта с навигатором и Telegram-бот для байкеров в Бишкеке.  
Пользователь регистрируется в боте, указывает имя и модель мотоцикла, затем открывает карту в Telegram Mini App. Карта показывает текущее местоположение (с направлением), позволяет строить маршруты по дорогам, переключать 3D-вид и искать адреса. Все данные о пользователях хранятся в PostgreSQL.

### Стек технологий

**Бэкенд:**
- Python 3.11
- FastAPI – REST API
- SQLAlchemy (async) – ORM
- PostgreSQL – база данных
- Alembic – миграции
- Aiogram 3.x – Telegram бот
- Docker, docker-compose – контейнеризация

**Фронтенд (карта):**
- MapLibre GL JS – векторная карта
- Leaflet – дополнительные слои
- OSRM – построение маршрутов
- Nominatim – поиск адресов (OpenStreetMap)
- Telegram Web App – интеграция с ботом

### Архитектура
Telegram Bot (aiogram) → FastAPI (бэкенд) → PostgreSQL
↓
MapLibre GL JS (карта)
↓
OSRM / Nominatim API



### Основные функции

- **Регистрация пользователя** в Telegram боте (имя, модель мотоцикла).
- **Аутентификация** через Telegram ID (JWT не используется, но можно добавить).
- **Геолокация** в реальном времени (кружок точности, направление движения).
- **3D-навигатор** – наклон и поворот карты для вида от третье лица.
- **Построение маршрутов** от текущего местоположения до любой точки по дорогам (OSRM).
- **Поиск адресов** через Nominatim (OpenStreetMap).
- **Профиль пользователя** – имя и модель мотоцикла (данные из БД).
- **Docker-деплой** – поднимается одной командой.

### Запуск проекта

#### ✅ Через Docker (рекомендуется)

1. Убедитесь, что установлены Docker и Docker Compose.
2. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/TheVit-dev/BadTripper.git
   cd BadTripper
Скопируйте .env.example в .env и заполните переменные:

BOT_TOKEN – токен Telegram бота

FASTAPI_URL – внешний URL (для ngrok или продакшена)

DATABASE_URL – подключение к PostgreSQL

Запустите контейнеры:

bash
docker-compose up --build
Бот будет доступен в Telegram, карта – по адресу http://localhost:8000/users/map

🐍 Локальный запуск (без Docker)
Установите PostgreSQL, создайте базу bad_tripper.

Клонируйте репозиторий.

Создайте виртуальное окружение и активируйте его.

Установите зависимости: pip install -r requirements.txt.

Создайте .env по образцу .env.example.

Выполните миграции (создание таблиц):

bash
alembic upgrade head
или создайте таблицы через Base.metadata.create_all.

Запустите FastAPI: uvicorn backend.main:app --reload

Запустите бота: python bot_telegram/main.py

Откройте карту: http://127.0.0.1:8000/users/map

Переменные окружения (.env)
text
BOT_TOKEN=ваш_токен_бота
FASTAPI_URL=http://127.0.0.1:8000   # или внешний URL через ngrok
DATABASE_URL=postgresql+asyncpg://postgres:пароль@localhost/bad_tripper
SECRET_KEY=... (если используется JWT)
Скриншоты
(добавьте сюда скриншоты карты, профиля, маршрута)

Лицензия
MIT

🇬🇧 English
Description
BadTripper is a web map with a navigator and a Telegram bot for bikers in Bishkek.
Users register in the bot (name, motorcycle model), then open the map in a Telegram Mini App. The map shows real-time location (with heading), allows route building via roads, 3D view, and address search. All user data is stored in PostgreSQL.

Tech Stack
Backend:

Python 3.11

FastAPI – REST API

SQLAlchemy (async) – ORM

PostgreSQL – database

Alembic – migrations

Aiogram 3.x – Telegram bot

Docker, docker-compose

Frontend (map):

MapLibre GL JS – vector map

Leaflet – additional layers

OSRM – route building

Nominatim – address search (OpenStreetMap)

Telegram Web App – bot integration

Features
User registration in Telegram bot (name, motorcycle model)

Authentication via Telegram ID (JWT optional)

Real-time geolocation (accuracy circle, heading)

3D navigator – tilt and rotate for third-person view

Route building from current location to any point (OSRM)

Address search via Nominatim (OpenStreetMap)

User profile – name and motorcycle model (from DB)

Docker deployment – single command setup

Run with Docker (recommended)
bash
git clone https://github.com/TheVit-dev/BadTripper.git
cd BadTripper
cp .env.example .env
# edit .env with your tokens and database URL
docker-compose up --build
Bot runs in Telegram

Map available at http://localhost:8000/users/map

Local Setup
Install PostgreSQL, create bad_tripper database.

Clone repo, create virtual environment, activate.

pip install -r requirements.txt

Create .env from .env.example

Run migrations or create tables.

Start FastAPI: uvicorn backend.main:app --reload

Start bot: python bot_telegram/main.py

Open map: http://127.0.0.1:8000/users/map

Environment Variables (.env)
text
BOT_TOKEN=your_bot_token
FASTAPI_URL=http://127.0.0.1:8000   # or external ngrok URL
DATABASE_URL=postgresql+asyncpg://postgres:password@localhost/bad_tripper
SECRET_KEY=... (if JWT used)
License
MIT

Repository: https://github.com/TheVit-dev/BadTripper


