import uuid
from datetime import datetime
from sqlalchemy import Column, String, Text, Boolean, DateTime, ForeignKey, Enum, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import enum
from app.core.database import Base


class ProjectStatus(str, enum.Enum):
    DRAFT = "draft"
    GENERATING = "generating"
    REVIEW = "review"
    RENDERING = "rendering"
    COMPLETE = "complete"
    FAILED = "failed"


class VideoDuration(str, enum.Enum):
    SHORT = "15s"
    MEDIUM = "30s"
    LONG = "60s"


class VideoPlatform(str, enum.Enum):
    TIKTOK = "tiktok"
    REELS = "reels"
    SHORTS = "shorts"


class Project(Base):
    __tablename__ = "projects"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    title = Column(String(255), nullable=False)
    topic = Column(Text, nullable=False)
    status = Column(Enum(ProjectStatus), default=ProjectStatus.DRAFT, nullable=False)
    thumbnail_url = Column(String(512), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    owner = relationship("User", back_populates="projects")
    settings = relationship("ProjectSettings", back_populates="project", uselist=False, cascade="all, delete-orphan")
    scripts = relationship("Script", back_populates="project", cascade="all, delete-orphan")
    scenes = relationship("Scene", back_populates="project", cascade="all, delete-orphan", order_by="Scene.order_index")
    assets = relationship("Asset", back_populates="project", cascade="all, delete-orphan")
    renders = relationship("Render", back_populates="project", cascade="all, delete-orphan")
    provider_jobs = relationship("ProviderJob", back_populates="project", cascade="all, delete-orphan")


class ProjectSettings(Base):
    __tablename__ = "project_settings"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False, unique=True)
    target_audience = Column(String(255), default="general audience")
    tone = Column(String(100), default="energetic")
    niche = Column(String(100), default="general")
    duration = Column(Enum(VideoDuration), default=VideoDuration.SHORT)
    platform = Column(Enum(VideoPlatform), default=VideoPlatform.TIKTOK)
    visual_style = Column(String(100), default="cinematic")
    voice_style = Column(String(100), default="professional")
    subtitle_style = Column(String(100), default="bold")
    cta = Column(Text, default="Follow for more!")
    created_at = Column(DateTime, default=datetime.utcnow)

    project = relationship("Project", back_populates="settings")
