from .base import *
from decouple import config


# Production environment
DEBUG = config("DEBUG", default=False, cast=bool)


# Security settings
SECURE_CONTENT_TYPE_NOSNIFF = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_SSL_REDIRECT = True