from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.models.project import Project
from app.models.render import Render, RenderStatus
from app.schemas.render import RenderResponse

router = APIRouter(prefix="/render", tags=["render"])


@router.post("/{project_id}", response_model=RenderResponse, status_code=201)
def start_render(
    project_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    project = _get_project(project_id, current_user, db)

    # Check for active renders
    active = db.query(Render).filter(
        Render.project_id == project_id,
        Render.status.in_([RenderStatus.QUEUED, RenderStatus.PROCESSING])
    ).first()
    if active:
        raise HTTPException(status_code=409, detail="A render is already in progress")

    render = Render(project_id=project.id)
    db.add(render)
    db.commit()
    db.refresh(render)

    # Queue Celery task
    try:
        from app.workers.tasks import run_render_task
        task = run_render_task.delay(str(project.id), str(render.id))
        render.celery_task_id = task.id
        db.commit()
    except Exception:
        # If Celery is unavailable, run synchronously in background
        import asyncio
        import threading
        from app.services.render import RenderService
        from app.core.database import SessionLocal

        def _run():
            _db = SessionLocal()
            try:
                _project = _db.query(Project).filter(Project.id == project_id).first()
                _render = _db.query(Render).filter(Render.id == str(render.id)).first()
                asyncio.run(RenderService().render_project(_project, _render, _db))
            finally:
                _db.close()

        thread = threading.Thread(target=_run, daemon=True)
        thread.start()

    db.refresh(render)
    return render


@router.get("/{project_id}/status", response_model=RenderResponse)
def get_render_status(
    project_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    _get_project(project_id, current_user, db)
    render = db.query(Render).filter(Render.project_id == project_id).order_by(Render.created_at.desc()).first()
    if not render:
        raise HTTPException(status_code=404, detail="No render found for this project")
    return render


@router.get("/{project_id}/history", response_model=list[RenderResponse])
def get_render_history(
    project_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    _get_project(project_id, current_user, db)
    return db.query(Render).filter(Render.project_id == project_id).order_by(Render.created_at.desc()).all()


def _get_project(project_id: str, user: User, db: Session) -> Project:
    p = db.query(Project).filter(Project.id == project_id, Project.owner_id == user.id).first()
    if not p:
        raise HTTPException(status_code=404, detail="Project not found")
    return p
