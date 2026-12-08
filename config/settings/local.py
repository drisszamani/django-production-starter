import os

from .base import *  # noqa: F403
from .base import postgres_database

DEBUG = True
SECRET_KEY = "django-insecure-local-development-only-not-for-deployment"
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "[::1]"]

DATABASES = {
    "default": postgres_database(
        name=os.environ.get("POSTGRES_DB", "starter"),
        user=os.environ.get("POSTGRES_USER", "starter"),
        password=os.environ.get("POSTGRES_PASSWORD", "starter-local"),
    ),
}
