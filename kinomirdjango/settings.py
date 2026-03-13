import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-замени-это-в-railway-variables')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.environ.get('DEBUG', 'False') == 'True'

ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', '*').split(',')

# Application definition
INSTALLED_APPS = [
    'unfold',
    'unfold.contrib.filters',
    'unfold.contrib.forms',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'cinema',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # ← для статики на Railway
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'kinomirdjango.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'kinomirdjango.wsgi.application'

# Database
DATABASE_URL = os.environ.get('DATABASE_URL')

if DATABASE_URL:
    import dj_database_url
    DATABASES = {
        'default': dj_database_url.config(default=DATABASE_URL, conn_max_age=600)
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Internationalization
LANGUAGE_CODE = 'ru-ru'
TIME_ZONE = 'Asia/Bishkek'
USE_I18N = True
USE_TZ = True

# Static files
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
# Django Unfold configuration
from django.templatetags.static import static
from django.urls import reverse_lazy

UNFOLD = {
    "SITE_TITLE": "КиноМир Админ",
    "SITE_HEADER": "🎬 КиноМир",
    "SITE_SUBHEADER": "Панель управления",
    "SITE_URL": "/",
    "SITE_ICON": {
        "light": lambda request: static("images/favicon.svg"),
        "dark": lambda request: static("images/favicon.svg"),
    },
    "SITE_SYMBOL": "movie",
    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": True,
    "COLORS": {
        "primary": {
            "50": "255, 245, 245",
            "100": "255, 220, 220",
            "200": "255, 180, 180",
            "300": "255, 130, 130",
            "400": "255, 80, 80",
            "500": "220, 38, 38",
            "600": "185, 28, 28",
            "700": "153, 27, 27",
            "800": "127, 29, 29",
            "900": "107, 30, 30",
            "950": "69, 10, 10",
        },
    },
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": True,
        "navigation": [
            {
                "title": "Фильмы",
                "separator": True,
                "items": [
                    {
                        "title": "Фильмы",
                        "icon": "movie",
                        "link": reverse_lazy("admin:cinema_film_changelist"),
                        "badge": "cinema.views.film_count",
                    },
                    {
                        "title": "Жанры",
                        "icon": "category",
                        "link": reverse_lazy("admin:cinema_genre_changelist"),
                    },
                ],
            },
            {
                "title": "Сеансы и расписание",
                "separator": True,
                "items": [
                    {
                        "title": "Залы",
                        "icon": "weekend",
                        "link": reverse_lazy("admin:cinema_hall_changelist"),
                    },
                    {
                        "title": "Сеансы",
                        "icon": "calendar_today",
                        "link": reverse_lazy("admin:cinema_screening_changelist"),
                    },
                ],
            },
            {
                "title": "Маркетинг",
                "separator": True,
                "items": [
                    {
                        "title": "Акции",
                        "icon": "local_offer",
                        "link": reverse_lazy("admin:cinema_promotion_changelist"),
                    },
                ],
            },
            {
                "title": "Контент сайта",
                "separator": True,
                "items": [
                    {
                        "title": "Настройки кинотеатра",
                        "icon": "settings",
                        "link": reverse_lazy("admin:cinema_cinemaconfiguration_changelist"),
                    },
                    {
                        "title": "Слайды Hero",
                        "icon": "slideshow",
                        "link": reverse_lazy("admin:cinema_heroslide_changelist"),
                    },
                ],
            },
            {
                "title": "Пользователи",
                "separator": True,
                "items": [
                    {
                        "title": "Пользователи",
                        "icon": "person",
                        "link": reverse_lazy("admin:auth_user_changelist"),
                    },
                    {
                        "title": "Группы",
                        "icon": "group",
                        "link": reverse_lazy("admin:auth_group_changelist"),
                    },
                ],
            },
        ],
    },
}
