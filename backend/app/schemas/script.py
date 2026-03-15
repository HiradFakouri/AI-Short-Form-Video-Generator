from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class SceneBase(BaseModel):
    order_index: int
    narration_line: Optional[str] = None
    on_screen_text: Optional[str] = None
    visual_prompt: Optional[str] = None
    estimated_duration: float = 3.0
    transition_type: str = "fade"


class SceneCreate(SceneBase):
    pass


class SceneResponse(SceneBase):
    id: str
    project_id: str
    image_asset_id: Optional[str] = None
    audio_asset_id: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class ScriptBase(BaseModel):
    title_hook: Optional[str] = None
    full_script: Optional[str] = None
    voiceover_text: Optional[str] = None
    subtitle_text: Optional[str] = None
    cta_line: Optional[str] = None


class ScriptUpdate(ScriptBase):
    pass


class ScriptResponse(ScriptBase):
    id: str
    project_id: str
    is_edited: bool
    version: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class GenerationRequest(BaseModel):
    project_id: str


class GenerationResponse(BaseModel):
    project_id: str
    script: ScriptResponse
    scenes: List[SceneResponse]
    message: str = "Generation complete"
