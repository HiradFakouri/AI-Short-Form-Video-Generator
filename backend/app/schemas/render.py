from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.render import RenderStatus


class RenderCreate(BaseModel):
    project_id: str


class RenderResponse(BaseModel):
    id: str
    project_id: str
    status: RenderStatus
    output_url: Optional[str] = None
    duration_seconds: Optional[float] = None
    file_size: Optional[str] = None
    error_message: Optional[str] = None
    progress: float = 0.0
    created_at: datetime
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class AssetResponse(BaseModel):
    id: str
    project_id: str
    asset_type: str
    filename: str
    public_url: Optional[str] = None
    file_size: Optional[int] = None
    mime_type: Optional[str] = None
    provider: str
    created_at: datetime

    class Config:
        from_attributes = True
