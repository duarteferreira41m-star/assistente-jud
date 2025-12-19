from fastapi import FastAPI

from app.api.api import api_router
from app.core.config import settings
from app.db.init_db import init_db
from app.db.session import engine

app = FastAPI(title=settings.app_name)


@app.on_event("startup")
def on_startup() -> None:
    init_db(engine)


@app.get("/")
def root() -> dict:
    return {"status": "ok", "app": settings.app_name}


@app.get("/health")
def health() -> dict:
    return {"status": "healthy"}


app.include_router(api_router, prefix=settings.api_prefix)