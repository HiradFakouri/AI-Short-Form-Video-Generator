from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.models.project import Project
from app.models.script import Script
from app.models.scene import Scene
from app.schemas.script import GenerationResponse, ScriptResponse, SceneResponse, ScriptUpdate
from app.services.generation import GenerationService

router = APIRouter(prefix="/generate", tags=["generation"])


@router.post("/{project_id}", response_model=GenerationResponse)
async def generate_content(
    project_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    project = db.query(Project).filter(Project.id == project_id, Project.owner_id == current_user.id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    service = GenerationService()
    script, scenes = await service.generate_content(project, db)

    return GenerationResponse(
        project_id=project_id,
        script=ScriptResponse.model_validate(script),
        scenes=[SceneResponse.model_validate(s) for s in scenes],
    )


@router.get("/{project_id}/script", response_model=ScriptResponse)
def get_script(project_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    _assert_owns_project(project_id, current_user, db)
    script = db.query(Script).filter(Script.project_id == project_id).first()
    if not script:
        raise HTTPException(status_code=404, detail="Script not found. Generate content first.")
    return script


@router.put("/{project_id}/script", response_model=ScriptResponse)
def update_script(
    project_id: str,
    body: ScriptUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    _assert_owns_project(project_id, current_user, db)
    script = db.query(Script).filter(Script.project_id == project_id).first()
    if not script:
        raise HTTPException(status_code=404, detail="Script not found")

    for field, value in body.model_dump(exclude_none=True).items():
        setattr(script, field, value)
    script.is_edited = True
    db.commit()
    db.refresh(script)
    return script


@router.get("/{project_id}/scenes", response_model=list[SceneResponse])
def get_scenes(project_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    _assert_owns_project(project_id, current_user, db)
    return db.query(Scene).filter(Scene.project_id == project_id).order_by(Scene.order_index).all()


def _assert_owns_project(project_id: str, user: User, db: Session):
    p = db.query(Project).filter(Project.id == project_id, Project.owner_id == user.id).first()
    if not p:
        raise HTTPException(status_code=404, detail="Project not found")
    return p
