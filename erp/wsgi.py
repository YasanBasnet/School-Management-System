import os
from decouple import config
from django.core.wsgi import get_wsgi_application


mode = config("DJANGO_ENV", default="development")

if mode == "production":
    settings_module = "erp.settings.production"
else:
    settings_module = "erp.settings.development"


os.environ.setdefault("DJANGO_SETTINGS_MODULE", settings_module)

application = get_wsgi_application()