"""
WSGI config for BBMS project.

Exposes the WSGI callable as a module-level variable named ``application``.
Vercel's Python runtime looks for an `app`/`handler` variable in the configured
module; we expose both `application` and `app` for compatibility.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "BBMS.settings")

application = get_wsgi_application()
# Vercel serverless entrypoint compatibility
app = application
