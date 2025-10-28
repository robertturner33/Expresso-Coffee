from fastapi import FastAPI
from .routes import router as customer_router
<<<<<<< HEAD

app = FastAPI(title="FastAPI Starter")
app.include_router(customer_router)
=======
from .domains.Promo_code.promo_routes import router as promo_router
from .domains.gift_card.gc_routes import router as gc_router

app = FastAPI(title="FastAPI Starter")
app.include_router(customer_router)
app.include_router(promo_router)
app.include_router(gc_router)
>>>>>>> ed14eb4 (added new router code to main file)
