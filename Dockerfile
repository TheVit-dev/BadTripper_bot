# Используем официальный стабильный и легковесный образ Python
FROM python:3.11-slim

# Устанавливаем рабочую директорию внутри контейнера
WORKDIR /app

# Запрещаем Python писать файлы .pyc на диск и буферизовать stdout/stderr (полезно для логов)
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Сначала копируем только requirements.txt, чтобы закешировать установку зависимостей
COPY requirements.txt .

# Обновляем pip и устанавливаем зависимости
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Копируем все остальные папки и файлы проекта в контейнер
COPY backend/ ./backend/
COPY bot_telegram/ ./bot_telegram/
COPY data_img/ ./data_img/

# Открываем порт (локально будет 8000, Render сам переназначит его через переменную $PORT)
EXPOSE 8000

# Команда для запуска FastAPI бэкенда при старте контейнера
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]