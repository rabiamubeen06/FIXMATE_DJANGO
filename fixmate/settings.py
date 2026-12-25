import os
from pathlib import Path

import dj_database_url
from dotenv import load_dotenv

from django.contrib.messages import constants as message_constants


# ==========================================================
# BASE CONFIGURATION
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


# ==========================================================
# SECURITY SETTINGS
# ==========================================================

SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-insecure-key")

DEBUG = os.getenv("DEBUG", "True").lower() == "true"

ALLOWED_HOSTS = [
    host.strip()
    for host in os.getenv(
        "ALLOWED_HOSTS",
        "127.0.0.1,localhost"
    ).split(",")
    if host.strip()
]

CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "CSRF_TRUSTED_ORIGINS", ""
    ).split(",")
    if origin.strip()
]


# ==========================================================
# APPLICATIONS
# ==========================================================

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Third-party apps
    "storages",

    # Project apps
    "catalog",
    "accounts",
    "marketplace",
]


# ==========================================================
# MIDDLEWARE
# ==========================================================

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


# ==========================================================
# URL AND TEMPLATE CONFIGURATION
# ==========================================================

ROOT_URLCONF = "fixmate.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "fixmate.wsgi.application"


# ==========================================================
# DATABASE CONFIGURATION
# ==========================================================

DATABASES = {
    "default": dj_database_url.config(
        default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
        conn_max_age=0,
        ssl_require=True,
    )
}


# ==========================================================
# CUSTOM USER MODEL
# ==========================================================

AUTH_USER_MODEL = "accounts.User"


# ==========================================================
# PASSWORD VALIDATION
# ==========================================================

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"
    },
]


# ==========================================================
# INTERNATIONALIZATION
# ==========================================================

LANGUAGE_CODE = "en-us"

TIME_ZONE = "Asia/Karachi"

USE_I18N = True

USE_TZ = True


# ==========================================================
# STATIC FILES
# ==========================================================

STATIC_URL = "/static/"

STATICFILES_DIRS = [
    BASE_DIR / "static",
]

STATIC_ROOT = BASE_DIR / "staticfiles"


# ==========================================================
# SUPABASE STORAGE CONFIGURATION
# ==========================================================

AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")

AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")

AWS_STORAGE_BUCKET_NAME = os.getenv(
    "AWS_STORAGE_BUCKET_NAME",
    "fixmate"
)

AWS_S3_ENDPOINT_URL = os.getenv("AWS_S3_ENDPOINT_URL")

AWS_S3_REGION_NAME = os.getenv("AWS_S3_REGION_NAME")

AWS_S3_ADDRESSING_STYLE = "path"

AWS_DEFAULT_ACL = None

AWS_QUERYSTRING_AUTH = False

# Public bucket URL from environment variables
SUPABASE_PUBLIC_URL = os.getenv(
    "SUPABASE_PUBLIC_URL", ""
).rstrip("/")

# Custom domain for generating public image URLs
AWS_S3_CUSTOM_DOMAIN = (
    SUPABASE_PUBLIC_URL
    .replace("https://", "")
    .replace("http://", "")
)

AWS_S3_URL_PROTOCOL = "https:"

MEDIA_URL = (
    f"{SUPABASE_PUBLIC_URL}/"
    if SUPABASE_PUBLIC_URL
    else "/media/"
)

MEDIA_ROOT = BASE_DIR / "media"


# ==========================================================
# FILE STORAGE BACKENDS
# ==========================================================

STORAGES = {
    "default": {
        "BACKEND": "storages.backends.s3.S3Storage",
        "OPTIONS": {
            "custom_domain": AWS_S3_CUSTOM_DOMAIN,
            "querystring_auth": False,
        },
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
    },
}


# ==========================================================
# DEFAULT PRIMARY KEY
# ==========================================================

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# ==========================================================
# AUTHENTICATION REDIRECTS
# ==========================================================

LOGIN_URL = "login"

LOGOUT_REDIRECT_URL = "home"


# ==========================================================
# DJANGO MESSAGES
# ==========================================================

MESSAGE_TAGS = {
    message_constants.ERROR: "error",
}


# ==========================================================
# COOKIE SECURITY
# ==========================================================

SESSION_COOKIE_SECURE = not DEBUG

CSRF_COOKIE_SECURE = not DEBUG