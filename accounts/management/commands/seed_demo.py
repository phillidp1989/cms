from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError

USERNAME = "demo"
PASSWORD = "demo-password"  # noqa: S105 - only ever created on a local database


class Command(BaseCommand):
    help = "Create invented sample data for local use."

    def handle(self, *args, **options):
        if not settings.DEBUG:
            raise CommandError("Sample data is for local development only.")
        user, _ = get_user_model().objects.get_or_create(
            username=USERNAME, defaults={"first_name": "Sam", "last_name": "Demo"}
        )
        user.set_password(PASSWORD)
        user.save()
        self.stdout.write(f"Sign in with {USERNAME} / {PASSWORD}")
