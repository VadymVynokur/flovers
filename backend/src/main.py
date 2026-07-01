from fastapi import FastAPI

from src.api.routers import auth, cart, employee, orders, products, users
from src.core.config import get_settings

settings = get_settings()
app = FastAPI(title=settings.app_name)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(orders.router)
app.include_router(employee.router)


@app.get("/health", tags=["system"])
def health_check():
    return {"status": "ok"}
