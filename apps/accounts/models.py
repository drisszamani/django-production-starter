from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """Project-owned identity model, extensible without replacing auth.User later."""
