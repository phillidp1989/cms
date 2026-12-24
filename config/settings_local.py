"""Local development and tests. Never use this for a system other people can reach."""

import os

for name, value in {
    "CMS_SECRET_KEY": "local-only-not-a-secret",
    "CMS_ALLOWED_HOSTS": "localhost,127.0.0.1",
    "CMS_DB_NAME": "cms",
    "CMS_DB_USER": "cms",
    "CMS_DB_PASSWORD": "cms",
    "CMS_DB_HOST": "127.0.0.1",
}.items():
    os.environ.setdefault(name, value)

from .settings import *  # noqa: E402, F403

DEBUG = True
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False
SECURE_SSL_REDIRECT = False
SECURE_HSTS_SECONDS = 0
