# --- 1) Build du frontend React -------------------------------------------
FROM node:22-slim AS front
WORKDIR /front
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci --ignore-scripts --no-audit --no-fund
COPY frontend/ ./
RUN npm run build

# --- 2) Dépendances JS du backend + CSS Bootstrap --------------------------
FROM node:22-slim AS backjs
WORKDIR /b
COPY backend/package.json backend/package-lock.json ./
RUN npm ci --no-audit --no-fund && npm install -g sass
COPY backend/wger/core/static ./wger/core/static
RUN sass wger/core/static/scss/main.scss wger/core/static/bootstrap-compiled.css

# --- 3) Image finale --------------------------------------------------------
FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app \
    DJANGO_SETTINGS_MODULE=settings.render \
    DJANGO_STATIC_ROOT=/app/static \
    DJANGO_MEDIA_ROOT=/tmp/media
WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends gettext \
    && rm -rf /var/lib/apt/lists/*

COPY backend/ /app/
RUN pip install --no-cache-dir . gunicorn whitenoise

COPY --from=backjs /b/node_modules /app/node_modules
COPY --from=backjs /b/wger/core/static/bootstrap-compiled.css* /app/wger/core/static/
# On remplace le frontend publié par wger par NOTRE frontend personnalisé
RUN rm -rf /app/node_modules/@wger-project/react-components/build
COPY --from=front /front/build /app/node_modules/@wger-project/react-components/build

RUN cd wger && env -u DJANGO_SETTINGS_MODULE django-admin compilemessages
RUN PS_DATABASE_URI=sqlite:////tmp/build.db SECRET_KEY=build DJANGO_DEBUG=False \
    python3 manage.py collectstatic --no-input

COPY deploy/start.sh /app/start.sh
RUN chmod +x /app/start.sh
ENV HOME=/tmp
RUN mkdir -p /tmp/media && chmod -R 777 /app /tmp/media
EXPOSE 8000
CMD ["/app/start.sh"]
