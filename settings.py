from pathlib import Path
from dotenv import load_dotenv

import os

# Загружаем .env

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

# --------------------------------------------------------------------
# Основные настройки
# --------------------------------------------------------------------

SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "CHANGE_ME"
)

DEBUG = (
    os.getenv("DEBUG", "False")
    == "True"
)

ALLOWED_HOSTS = os.getenv(
    "ALLOWED_HOSTS",
    "127.0.0.1,localhost"
).split(",")

# --------------------------------------------------------------------
# Приложения
# --------------------------------------------------------------------

INSTALLED_APPS = [

    # Django

    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Bootstrap Forms

    "crispy_forms",
    "crispy_bootstrap5",

    # Наши приложения

    "core",
    "accounts",
    "tasks",
    "telegram_bot",
]

CRISPY_ALLOWED_TEMPLATE_PACKS = (
    "bootstrap5"
)

CRISPY_TEMPLATE_PACK = (
    "bootstrap5"
)

# --------------------------------------------------------------------
# Middleware
# --------------------------------------------------------------------

MIDDLEWARE = [

    "django.middleware.security.SecurityMiddleware",

    "django.contrib.sessions.middleware.SessionMiddleware",

    "django.middleware.common.CommonMiddleware",

    "django.middleware.csrf.CsrfViewMiddleware",

    "django.contrib.auth.middleware.AuthenticationMiddleware",

    "django.contrib.messages.middleware.MessageMiddleware",

    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# --------------------------------------------------------------------
# URL и шаблоны
# --------------------------------------------------------------------

ROOT_URLCONF = "todo.urls"

TEMPLATES = [

    {
        "BACKEND":
            "django.template.backends.django.DjangoTemplates",

        "DIRS": [
            BASE_DIR / "templates"
        ],

        "APP_DIRS": True,

        "OPTIONS": {

            "context_processors": [

                "django.template.context_processors.request",

                "django.contrib.auth.context_processors.auth",

                "django.contrib.messages.context_processors.messages",

                "core.context_processors.telegram_settings",
            ]
        }
    }
]

WSGI_APPLICATION = "todo.wsgi.application"

# --------------------------------------------------------------------
# PostgreSQL
# --------------------------------------------------------------------
'''
DATABASES = {

    "default": {

        "ENGINE":
            "django.db.backends.postgresql",

        "NAME":
            os.getenv("DB_NAME"),

        "USER":
            os.getenv("DB_USER"),

        "PASSWORD":
            os.getenv("DB_PASSWORD"),

        "HOST":
            os.getenv("DB_HOST"),

        "PORT":
            os.getenv("DB_PORT"),
    }
}

'''


DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}



# --------------------------------------------------------------------
# Пароли
# --------------------------------------------------------------------

AUTH_PASSWORD_VALIDATORS = [

    {
        "NAME":
        "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"
    },

    {
        "NAME":
        "django.contrib.auth.password_validation.MinimumLengthValidator"
    },

    {
        "NAME":
        "django.contrib.auth.password_validation.CommonPasswordValidator"
    },

    {
        "NAME":
        "django.contrib.auth.password_validation.NumericPasswordValidator"
    },
]

# --------------------------------------------------------------------
# Локализация
# --------------------------------------------------------------------

LANGUAGE_CODE = "ru"

TIME_ZONE = "Europe/Kyiv"

USE_I18N = True

USE_TZ = True

# --------------------------------------------------------------------
# Статика
# --------------------------------------------------------------------

STATIC_URL = "/static/"

STATIC_ROOT = (
    BASE_DIR / "staticfiles"
)

STATICFILES_DIRS = [
    BASE_DIR / "static"
]

# --------------------------------------------------------------------
# Медиа
# --------------------------------------------------------------------

MEDIA_URL = "/media/"

MEDIA_ROOT = (
    BASE_DIR / "media"
)

# --------------------------------------------------------------------
# Авторизация
# --------------------------------------------------------------------

LOGIN_URL = "/login/"

LOGIN_REDIRECT_URL = "/"

LOGOUT_REDIRECT_URL = "/login/"

# --------------------------------------------------------------------
# Email
# --------------------------------------------------------------------

EMAIL_BACKEND = (
    "django.core.mail.backends.smtp.EmailBackend"
)

EMAIL_HOST = os.getenv(
    "EMAIL_HOST",
    ""
)

EMAIL_PORT = int(
    os.getenv(
        "EMAIL_PORT",
        587
    )
)

EMAIL_USE_TLS = True

EMAIL_HOST_USER = os.getenv(
    "EMAIL_HOST_USER",
    ""
)

EMAIL_HOST_PASSWORD = os.getenv(
    "EMAIL_HOST_PASSWORD",
    ""
)

# --------------------------------------------------------------------
# Telegram
# --------------------------------------------------------------------

BOT_TOKEN = os.getenv(
    "BOT_TOKEN",
    ""
)

TELEGRAM_BOT_USERNAME = os.getenv(
    "TELEGRAM_BOT_USERNAME",
    ""
)

# --------------------------------------------------------------------
# Django
# --------------------------------------------------------------------

DEFAULT_AUTO_FIELD = (
    "django.db.models.BigAutoField"
)
