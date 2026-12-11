#!/bin/bash
# Démarrage : prépare la base (1re fois), applique les migrations, fixe le mot de passe admin, lance gunicorn.
set -e
cd /app

export MALLOC_ARENA_MAX=2

if ! python3 manage.py shell -c "import sys; from django.contrib.auth.models import User; sys.exit(0 if User.objects.filter(username='admin').exists() else 1)" >/dev/null 2>&1; then
    if ! wger bootstrap --no-process-static; then
        echo "Initialisation de la base impossible, arrêt."
        exit 1
    fi
fi

python3 manage.py migrate --no-input

if [ -n "$ADMIN_PASSWORD" ]; then
python3 manage.py shell -c "
import os
from django.contrib.auth.models import User
u = User.objects.filter(username='admin').first()
if u:
    u.set_password(os.environ['ADMIN_PASSWORD']); u.save(); print('Mot de passe admin mis à jour')
"
fi

exec gunicorn wger.wsgi:application \
    --bind 0.0.0.0:${PORT:-8000} \
    --workers 1 --timeout 120 --max-requests 200 --max-requests-jitter 30
