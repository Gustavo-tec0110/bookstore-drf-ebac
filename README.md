<p align="center">
  <img src="docs/banner.svg" alt="Bookstore API — catálogo e pedidos de livraria" width="100%">
</p>

<p align="center">
  <a href="https://github.com/Gustavo-tec0110/bookstore-drf-ebac/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/Gustavo-tec0110/bookstore-drf-ebac/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="Status" src="https://img.shields.io/badge/status-demonstra%C3%A7%C3%A3o-b45309">
  <img alt="Django REST Framework" src="https://img.shields.io/badge/DRF-3.17-a30000">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-16-4169e1?logo=postgresql&logoColor=white">
  <img alt="Licença" src="https://img.shields.io/badge/licen%C3%A7a-MIT-2563eb">
</p>

# Bookstore API

API REST para catálogo e pedidos de uma livraria. O projeto separa produtos, categorias e pedidos, protege operações de compra com autenticação por token e está preparado para execução local, Docker e deploy no Render.

## Screenshots

O projeto não possui interface gráfica própria. Suas evidências principais são os endpoints publicados, o health check e a suíte automatizada; a documentação OpenAPI permanece registrada como melhoria futura.

## Demonstração

- API publicada: <https://bookstore-drf-ebac.onrender.com>
- Health check: <https://bookstore-drf-ebac.onrender.com/health/>

## Funcionalidades

- leitura pública do catálogo e mutações restritas a administradores;
- paginação das coleções;
- pedidos vinculados e visíveis somente ao usuário autenticado;
- autenticação por token;
- PostgreSQL em produção e SQLite no desenvolvimento;
- endpoint de saúde;
- Docker Compose para aplicação e banco;
- testes automatizados e CI com PostgreSQL;
- entrega condicional via deploy hook do Render.

## Arquitetura

```mermaid
flowchart LR
    Client["Cliente HTTP"] --> DRF["ViewSets / Serializers"]
    DRF --> Auth["Token Authentication"]
    DRF --> Domain["Products e Orders"]
    Domain --> DB["PostgreSQL"]
```

## Tecnologias

Python 3.11, Django 5.2, Django REST Framework, PostgreSQL, Poetry, Docker, Gunicorn, WhiteNoise e GitHub Actions.

## Como executar

```bash
git clone https://github.com/Gustavo-tec0110/bookstore-drf-ebac.git
cd bookstore-drf-ebac
poetry install
poetry run python manage.py migrate
poetry run python manage.py runserver
```

A API estará em `http://127.0.0.1:8000/`.

Com Docker:

```bash
docker compose up --build
```

## Configuração

Copie `.env.example` para `.env` e ajuste:

```env
SECRET_KEY=change-me
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=postgresql://user:password@localhost:5432/bookstore
```

## API e autorização

- produtos e categorias podem ser consultados sem autenticação;
- criação, alteração e remoção do catálogo exigem um usuário administrador;
- cada usuário autenticado acessa apenas os próprios pedidos;
- o proprietário do pedido é definido pelo token, nunca pelo corpo da requisição.

## Testes e qualidade

```bash
poetry run python manage.py check
poetry run python manage.py check --deploy --fail-level ERROR
poetry run python manage.py makemigrations --check --dry-run
poetry run python manage.py test
poetry run python manage.py collectstatic --noinput
```

A CI usa PostgreSQL 16. O workflow de entrega só aciona o Render depois de uma execução bem-sucedida da CI na `main` e requer o segredo `RENDER_DEPLOY_HOOK_URL`.

## Estrutura do projeto

```text
bookstore/              # configuração Django
product/                # catálogo, serializers, views e testes
order/                  # pedidos, autenticação e testes
.github/workflows/      # CI e entrega contínua
docker-compose.yml      # aplicação + PostgreSQL
```

## Aprendizados

- organização de recursos REST com ViewSets e serializers;
- proteção de pedidos por autenticação e vínculo com o usuário;
- automação de testes com PostgreSQL antes da entrega contínua.

## Próximas melhorias

- [ ] documentação OpenAPI;
- [ ] filtros por categoria, preço e disponibilidade;
- [ ] cobertura de testes publicada na CI;
- [ ] versionamento explícito dos endpoints.

## Contribuição

Pull Requests devem incluir teste para qualquer alteração de regra de negócio e passar por todas as etapas da CI.

## Licença

Distribuído sob a licença MIT. Consulte [LICENSE](LICENSE).

## Autor

Desenvolvido por **Gustavo Lopes** — [GitHub](https://github.com/Gustavo-tec0110).
