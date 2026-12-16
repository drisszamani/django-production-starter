from .base import *  # noqa: F403
from .base import postgres_database, required_env

SECRET_KEY = "django-insecure-test-key-never-use-in-deployment"
ALLOWED_HOSTS = ["testserver"]
DATABASES = {
    "default": postgres_database(
        name=required_env("POSTGRES_DB"),
        user=required_env("POSTGRES_USER"),
        password=required_env("POSTGRES_PASSWORD"),
    ),
}
