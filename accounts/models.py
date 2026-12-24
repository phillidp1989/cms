from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """The project's own user model, because Django cannot easily change to one later."""
