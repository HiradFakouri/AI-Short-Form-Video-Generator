from pydantic import BaseModel, field_validator
from typing import Optional, List
from datetime import datetime
from app.models.project import ProjectStatus, VideoDuration, VideoPlatform


class ProjectSettingsCreate(BaseModel):
    target_audience: str = "general audience"
    tone: str = "energetic"
    niche: str = "general"
    duration: VideoDuration = VideoDuration.SHORT
    platform: VideoPlatform = VideoPlatform.TIKTOK
    visual_style: str = "cinematic"
    voice_style: str = "professional"
    subtitle_style: str = "bold"
    cta: str = "Follow for more!"


class ProjectSettingsResponse(ProjectSettingsCreate):
    id: str

    class Config:
        from_attributes = True


class ProjectCreate(BaseModel):
    title: str
    topic: str
    settings: Optional[ProjectSettingsCreate] = None

    @field_validator("title")
    @classmethod
    def title_not_empty(cls, v):
        if not v.strip():
            raise ValueError("Title cannot be empty")
        return v.strip()


class ProjectUpdate(BaseModel):
    title: Optional[str] = None
    topic: Optional[str] = None
    status: Optional[ProjectStatus] = None
    settings: Optional[ProjectSettingsCreate] = None


class ProjectResponse(BaseModel):
    id: str
    title: str
    topic: str
    status: ProjectStatus
    thumbnail_url: Optional[str]
    created_at: datetime
    updated_at: datetime
    settings: Optional[ProjectSettingsResponse]

    class Config:
        from_attributes = True


class ProjectListResponse(BaseModel):
    projects: List[ProjectResponse]
    total: int
    page: int
    per_page: int
