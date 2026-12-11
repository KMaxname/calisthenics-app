"""
Réglages pour l'hébergement gratuit (Render + base Postgres externe).

Reprend settings.main et ajoute :
 - WhiteNoise pour servir les fichiers statiques sans nginx
 - cookies sécurisés (HTTPS)
 - inscription publique désactivée par défaut (appli personnelle)
"""

# Standard Library
import os

from settings.main import *  # noqa: F401,F403
from settings.main import MIDDLEWARE as _MIDDLEWARE
from settings.main import WGER_SETTINGS

MIDDLEWARE = list(_MIDDLEWARE)
_security = 'django.middleware.security.SecurityMiddleware'
_idx = MIDDLEWARE.index(_security) + 1 if _security in MIDDLEWARE else 0
MIDDLEWARE.insert(_idx, 'whitenoise.middleware.WhiteNoiseMiddleware')

WHITENOISE_AUTOREFRESH = False
WHITENOISE_USE_FINDERS = False

_https = SITE_URL.startswith('https://')  # noqa: F405
SESSION_COOKIE_SECURE = _https
CSRF_COOKIE_SECURE = _https

WGER_SETTINGS['ALLOW_REGISTRATION'] = os.environ.get('ALLOW_REGISTRATION', 'False') == 'True'
WGER_SETTINGS['ALLOW_GUEST_USERS'] = os.environ.get('ALLOW_GUEST_USERS', 'False') == 'True'
