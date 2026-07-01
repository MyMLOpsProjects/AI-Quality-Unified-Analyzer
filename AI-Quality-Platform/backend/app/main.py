from fastapi import FastAPI

from app.config.settings import settings
from app.core.logger import logger

from app.database.db import engine
from app.database.base import Base

from app.api.router import router

from app.common.exceptions import global_exception_handler
from app.investigation.model import Investigation

# Import models so SQLAlchemy registers them
import app.models
import app.devices.model
import app.logs.model

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI Quality Platform for Embedded & Android Systems",
)

app.include_router(router)


@app.on_event("startup")
async def startup():

    logger.info("=" * 60)
    logger.info(f"{settings.APP_NAME} Started")
    logger.info("Database Connected")
    logger.info("=" * 60)


@app.get("/")
async def home():
    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "Running",
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }

app.add_exception_handler(
    Exception,
    global_exception_handler
)    