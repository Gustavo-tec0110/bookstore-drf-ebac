FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    POETRY_VERSION=2.4.1 \
    POETRY_VIRTUALENVS_CREATE=false \
    POETRY_NO_INTERACTION=1

WORKDIR /app

RUN pip install --no-cache-dir "poetry==$POETRY_VERSION"

COPY pyproject.toml poetry.lock ./
RUN poetry install --only main --no-root

COPY . .
RUN SECRET_KEY=collectstatic-build-key python manage.py collectstatic --noinput \
    && addgroup --system bookstore \
    && adduser --system --ingroup bookstore bookstore \
    && chown -R bookstore:bookstore /app

USER bookstore

EXPOSE 8000

CMD ["sh", "-c", "python manage.py migrate --noinput && gunicorn bookstore.wsgi:application --bind 0.0.0.0:${PORT:-8000} --workers 2 --timeout 60"]
