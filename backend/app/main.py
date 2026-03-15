from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from loguru import logger
import os

from app.core.config import settings
from app.api.v1 import auth, projects, generation, render, assets, health

limiter = Limiter(key_func=get_remote_address, default_limits=[f"{settings.RATE_LIMIT_PER_MINUTE}/minute"])

app = FastAPI(
    title="AI Short-Form Video Generator",
    description="Generate viral short-form videos with AI",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.get_cors_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static file serving for local storage
storage_path = os.path.abspath(settings.STORAGE_LOCAL_PATH)
os.makedirs(storage_path, exist_ok=True)
app.mount("/storage", StaticFiles(directory=storage_path), name="storage")

# Register routers
PREFIX = "/api/v1"
app.include_router(auth.router, prefix=PREFIX)
app.include_router(projects.router, prefix=PREFIX)
app.include_router(generation.router, prefix=PREFIX)
app.include_router(render.router, prefix=PREFIX)
app.include_router(assets.router, prefix=PREFIX)
app.include_router(health.router, prefix=PREFIX)


@app.on_event("startup")
async def startup():
    logger.info(f"AI Video Generator API starting in {settings.APP_ENV} mode")
    # Create DB tables if they don't exist (for dev)
    if settings.APP_ENV == "development":
        from app.core.database import engine, Base
        import app.models  # noqa - ensures models are loaded
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables created/verified")


@app.get("/")
def root():
    return {"message": "AI Short-Form Video Generator API", "docs": "/api/docs"}
