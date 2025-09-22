"""
WSGI config for care_companion project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'care_companion.settings')

application = get_wsgi_application()
