#!/bin/bash
# ======================================
# КиноМир — Setup Script
# ======================================
set -e

echo "🎬 Настройка КиноМир Django проекта..."
echo ""

# Install dependencies
echo "📦 Установка зависимостей..."
pip install -r requirements.txt

echo ""
echo "🗄️  Применение миграций..."
python manage.py migrate

echo ""
echo "📂 Загрузка начальных данных..."
python manage.py loaddata cinema/fixtures/initial_data.json
python manage.py loaddata cinema/fixtures/film_genres.json

echo ""
echo "👤 Создание суперпользователя..."
echo "   (введите логин/пароль для входа в админку)"
python manage.py createsuperuser

echo ""
echo "📁 Сбор статических файлов..."
python manage.py collectstatic --noinput

echo ""
echo "✅ Готово! Запустите сервер командой:"
echo "   python manage.py runserver"
echo ""
echo "🌐 Сайт:   http://127.0.0.1:8000/"
echo "⚙️  Админка: http://127.0.0.1:8000/admin/"
