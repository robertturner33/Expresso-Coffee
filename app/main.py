from fastapi import FastAPI
from app.routers import root_router
from app.routers.customer import router as customer_router

app = FastAPI(title="FastAPI")
app.include_router(customer_router)
