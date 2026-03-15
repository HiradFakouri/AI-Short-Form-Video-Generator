from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import os
from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.models.project import Project
from app.models.asset import Asset
from app.schemas.render import AssetResponse

router = APIRouter(prefix="/assets", tags=["assets"])


@router.get("/project/{project_id}", response_model=list[AssetResponse])
def list_project_assets(
    project_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    _assert_owns(project_id, current_user, db)
    return db.query(Asset).filter(Asset.project_id == project_id).order_by(Asset.created_at.desc()).all()


@router.get("/{asset_id}", response_model=AssetResponse)
def get_asset(asset_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    asset = db.query(Asset).filter(Asset.id == asset_id).first()
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")
    _assert_owns(str(asset.project_id), current_user, db)
    return asset


@router.get("/{asset_id}/download")
def download_asset(asset_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    asset = db.query(Asset).filter(Asset.id == asset_id).first()
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")
    _assert_owns(str(asset.project_id), current_user, db)

    if not os.path.exists(asset.storage_path):
        raise HTTPException(status_code=404, detail="File not found on disk")

    return FileResponse(
        asset.storage_path,
        filename=asset.filename,
        media_type=asset.mime_type or "application/octet-stream",
    )


def _assert_owns(project_id: str, user: User, db: Session):
    p = db.query(Project).filter(Project.id == project_id, Project.owner_id == user.id).first()
    if not p:
        raise HTTPException(status_code=404, detail="Project not found")
