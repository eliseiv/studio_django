"""Dev-only settings (SQLite, без MySQL) — только для локального просмотра."""
from .settings import *  # noqa

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db_dev.sqlite3',
    }
}

DEBUG = True
SECRET_KEY = 'dev-only-insecure-key'
ALLOWED_HOSTS = ['*']
MIDDLEWARE = [m for m in MIDDLEWARE if 'license_guard' not in m]
