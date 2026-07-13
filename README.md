# Bookstore

Projeto Django com Django REST Framework usado nas atividades da EBAC.

```bash
poetry install
poetry run python manage.py migrate
poetry run python manage.py runserver
```

## Docker

```bash
docker build -t bookstore .
docker run --rm -p 8000:8000 bookstore
```

Ou, com Docker Compose:

```bash
docker compose up --build
```

O Compose conecta a aplicação ao PostgreSQL pela rede `bookstore-network`.

Os testes também são executados automaticamente pelo GitHub Actions.
