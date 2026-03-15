from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.core.database import get_db
from app.core.config import settings
from app.providers.factory import get_script_provider, get_voice_provider, get_image_provider

router = APIRouter(prefix="/health", tags=["health"])


@router.get("")
def health_check(db: Session = Depends(get_db)):
    db_ok = True
    try:
        db.execute(text("SELECT 1"))
    except Exception:
        db_ok = False

    return {
        "status": "ok" if db_ok else "degraded",
        "database": "connected" if db_ok else "disconnected",
        "providers": {
            "llm": get_script_provider().provider_name,
            "voice": get_voice_provider().provider_name,
            "image": get_image_provider().provider_name,
        },
        "version": "1.0.0",
        "environment": settings.APP_ENV,
    }
