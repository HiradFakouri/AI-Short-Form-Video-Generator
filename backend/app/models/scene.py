import uuid
from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Integer, Float
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base


class Scene(Base):
    __tablename__ = "scenes"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False)
    order_index = Column(Integer, nullable=False, default=0)
    narration_line = Column(Text, nullable=True)
    on_screen_text = Column(Text, nullable=True)
    visual_prompt = Column(Text, nullable=True)
    estimated_duration = Column(Float, default=3.0)
    transition_type = Column(String(50), default="fade")
    image_asset_id = Column(UUID(as_uuid=True), ForeignKey("assets.id"), nullable=True)
    audio_asset_id = Column(UUID(as_uuid=True), ForeignKey("assets.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    project = relationship("Project", back_populates="scenes")
    image_asset = relationship("Asset", foreign_keys=[image_asset_id])
    audio_asset = relationship("Asset", foreign_keys=[audio_asset_id])
