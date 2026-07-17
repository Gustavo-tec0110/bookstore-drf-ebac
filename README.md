# Bookstore API

API REST para catálogo e pedidos de uma livraria, preparada para execução local, Docker e entrega contínua no Heroku.

**Aplicação online:** https://bookstore-drf-ebac.onrender.com  
**Health check:** https://bookstore-drf-ebac.onrender.com/health/

[![Entrega contínua](https://github.com/Gustavo-tec0110/bookstore-drf-ebac/actions/workflows/deploy.yml/badge.svg)](https://github.com/Gustavo-tec0110/bookstore-drf-ebac/actions/workflows/deploy.yml)

## Recursos

- produtos e categorias com paginação;
- pedidos autenticados por token;
- PostgreSQL em produção e SQLite no desenvolvimento;
- endpoint de saúde em `/health/`;
- arquivos estáticos servidos com WhiteNoise;
- testes automáticos e deploy pela branch `main` com GitHub Actions.

## Execução local

```bash
poetry install
poetry run python manage.py migrate
poetry run python manage.py runserver
```

A API estará disponível em `http://127.0.0.1:8000/`.

## Testes

```bash
poetry run python manage.py check
poetry run python manage.py makemigrations --check --dry-run
poetry run python manage.py test
```

## Docker

```bash
docker compose up --build
```

O Compose conecta a aplicação ao PostgreSQL pela rede `bookstore-network`.

## Entrega contínua

O workflow `.github/workflows/deploy.yml` valida migrações, executa os testes com PostgreSQL, coleta os arquivos estáticos e publica no Heroku após alterações na `main`.

Variáveis necessárias no GitHub:

- segredo `HEROKU_API_KEY`;
- variável `HEROKU_APP_NAME`;
- variável `HEROKU_EMAIL`.

Veja `.env.example` para as variáveis usadas pela aplicação.
