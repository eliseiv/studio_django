# Studio Django

Фото-студия на Django 5.2 + Bootstrap 5 + MySQL.

## Стек

- Python 3.12 / Django 5.2
- MySQL 8.0
- Bootstrap 5 + Slick Slider (Slider Syncing) + GLightbox
- django-filer — загрузка изображений
- django-admin-sortable2 — drag & drop сортировка в админке
- Gunicorn + Nginx (production)
- Docker Compose

---


## Быстрый старт (Docker)

```bash
# 1. Скопировать и настроить .env
cp .env.example .env

# 2. Запустить
docker compose up -d --build
```

Открыть: http://localhost  
Админка: http://localhost/admin/

Имя root
Пароль root

---

## Локальная разработка

```bash
# Создать venv
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Установить зависимости
pip install -r req.pip

# Настроить .env (изменить DB_HOST=localhost)
cp .env.example .env

# Применить миграции
python manage.py migrate

# Создать суперпользователя
python manage.py createsuperuser

# Запустить сервер разработки
python manage.py runserver
```

---

## Структура

```
studio_django/
├── config/              # Настройки Django (settings, urls, wsgi)
├── apps/
│   └── slider/          # Приложение слайдера
│       ├── models.py    # Модель SliderItem
│       ├── admin.py     # Настройки админки с превью
│       ├── views.py     # IndexView
│       └── templates/
├── middleware/
│   └── license_guard.py # Защитный механизм
├── templates/           # Базовые шаблоны
├── static/              # CSS, JS
├── nginx/               # Конфигурация Nginx
├── req.pip              # Зависимости
├── docker-compose.yml
└── Dockerfile
```

---

## Работа с изображениями

1. Войдите в **Админку → Файлы → Изображения** — загрузите фото
2. Перейдите в **Слайдер → Слайды** — добавьте записи
3. Перетащите слайды мышью для изменения порядка
4. На главной странице слайдер обновится автоматически

---

## Переменные окружения

| Переменная | Описание | По умолчанию |
|---|---|---|
| `SECRET_KEY` | Django Secret Key | — |
| `DEBUG` | Режим отладки | `False` |
| `ALLOWED_HOSTS` | Разрешённые хосты | `localhost` |
| `DB_NAME` | Имя БД | `studio_django` |
| `DB_USER` | Пользователь БД | `studio_user` |
| `DB_PASSWORD` | Пароль БД | — |
| `DB_HOST` | Хост БД | `db` (docker) |
| `DB_PORT` | Порт БД | `3306` |
| `LICENSE_ISSUED` | Дата выдачи лицензии (YYYY-MM-DD) | — |
| `LICENSE_DEMO_DAYS` | Срок демо-периода (дней) | `30` |
| `CANARY_WEBHOOK_URL` | Webhook для уведомлений | — |
