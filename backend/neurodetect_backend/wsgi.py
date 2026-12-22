"""WSGI config for neurodetect_backend project."""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "neurodetect_backend.settings")

application = get_wsgi_application()
