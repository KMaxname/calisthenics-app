#!/bin/bash
# Démarrage : prépare la base (1re fois), applique les migrations, fixe le mot de passe admin, lance gunicorn.
set -e
cd /app

if ! wger bootstrap --no-process-static; then
    echo "Initialisation de la base impossible, arrêt."
    exit 1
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
    --workers 1 --threads 4 --timeout 120
