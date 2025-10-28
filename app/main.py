from fastapi import FastAPI
from .routes import router as customer_router
from .domains.Promo_code.promo_routes import router as promo_router

app = FastAPI(title="FastAPI Starter")
app.include_router(customer_router)
app.include_router(promo_router)
