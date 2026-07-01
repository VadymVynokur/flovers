# Flower Shop API

REST API for a flower shop platform built with FastAPI, SQLAlchemy 2.0, Alembic, PostgreSQL, JWT auth, and a Router -> Service -> Repository structure.

## Run locally with Docker

```bash
docker compose up --build
```

Then apply migrations and seed data:

```bash
docker compose exec api alembic upgrade head
docker compose exec api python -m scripts.seed
```

API docs: http://localhost:8000/docs

Seeded employee account:

- email: `employee@flowers.local`
- password: `employee123`

## Main endpoints

- `POST /auth/register`
- `POST /auth/login`
- `GET /users/me`
- `GET /products`
- `GET /products/{product_id}`
- `GET /cart`
- `POST /cart`
- `DELETE /cart/{item_id}`
- `POST /orders`
- `GET /orders/my`
- `GET /employee/orders`
- `PATCH /employee/orders/{order_id}/status`
- `PATCH /employee/orders/items/{item_id}/status`

## Architecture notes

- Routers only handle HTTP-level concerns.
- Services own business rules and transaction boundaries.
- Repositories isolate SQLAlchemy queries.
- Role checks are implemented as FastAPI dependencies.
- Order checkout updates product stock, creates order items, computes totals, and clears the cart in one transaction.
