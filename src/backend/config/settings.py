"""Proof-of-concept settings (PA2, component F). Not the production configuration."""
import os

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "poc-only-not-a-secret")
DEBUG = False
ALLOWED_HOSTS = ["*"]
INSTALLED_APPS = [
    "django.contrib.postgres",
    "django.contrib.contenttypes",
    "rest_framework",
    "catalog",
    "booking",
]
MIDDLEWARE = []
ROOT_URLCONF = "config.urls"
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ.get("POSTGRES_DB", "dap"),
        "USER": os.environ.get("POSTGRES_USER", "dap"),
        "PASSWORD": os.environ.get("POSTGRES_PASSWORD", "dap"),
        "HOST": os.environ.get("POSTGRES_HOST", "localhost"),
        "PORT": os.environ.get("POSTGRES_PORT", "5432"),
        "CONN_MAX_AGE": 60,
    }
}
REDIS_URL = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
USE_TZ = True
TIME_ZONE = "UTC"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [],
    "DEFAULT_PERMISSION_CLASSES": [],
    "UNAUTHENTICATED_USER": None,
}
# Protection levels of the booking module (requirement NFR-1).
# The PostgreSQL exclusion constraint is always on: it is the baseline of RQ2.
BOOKING_PROTECTION = {
    "hold": os.environ.get("BOOKING_HOLD", "1") == "1",
    "lock": os.environ.get("BOOKING_LOCK", "1") == "1",
}
HOLD_TTL_SECONDS = 300
