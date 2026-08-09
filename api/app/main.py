import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import get_settings
from app.middleware import RequestIdMiddleware
from app.db import init_db
from app.routers import auth, billing

logging.basicConfig(level=logging.INFO)


@asynccontextmanager
async def lifespan(_: FastAPI):
    await init_db()
    yield


settings = get_settings()
app = FastAPI(title=settings.app_name, version="0.1.0", lifespan=lifespan)
app.add_middleware(RequestIdMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth.router)
app.include_router(billing.router)


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "service": settings.app_name, "version": "0.2.0"}


@app.get("/ready")
async def ready() -> dict:
    return {"status": "ready", "service": settings.app_name, "database": "ok"}
