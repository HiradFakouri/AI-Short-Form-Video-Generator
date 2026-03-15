import asyncio
import uuid
from app.workers.celery_app import celery_app
from app.core.database import SessionLocal
from loguru import logger


@celery_app.task(bind=True, name="tasks.run_render", max_retries=2)
def run_render_task(self, project_id: str, render_id: str):
    """Celery task to run the video render pipeline."""
    from app.models.project import Project
    from app.models.render import Render
    from app.services.render import RenderService

    db = SessionLocal()
    try:
        project = db.query(Project).filter(Project.id == project_id).first()
        render = db.query(Render).filter(Render.id == render_id).first()

        if not project or not render:
            logger.error(f"Project or render not found: {project_id}, {render_id}")
            return

        service = RenderService()
        asyncio.run(service.render_project(project, render, db))
        return {"status": "complete", "render_id": render_id}

    except Exception as e:
        logger.error(f"Render task failed: {e}")
        self.retry(exc=e, countdown=30)
    finally:
        db.close()


@celery_app.task(bind=True, name="tasks.run_generation", max_retries=2)
def run_generation_task(self, project_id: str):
    """Celery task to run content generation."""
    from app.models.project import Project
    from app.services.generation import GenerationService

    db = SessionLocal()
    try:
        project = db.query(Project).filter(Project.id == project_id).first()
        if not project:
            logger.error(f"Project not found: {project_id}")
            return

        service = GenerationService()
        asyncio.run(service.generate_content(project, db))
        return {"status": "complete", "project_id": project_id}

    except Exception as e:
        logger.error(f"Generation task failed: {e}")
        self.retry(exc=e, countdown=15)
    finally:
        db.close()
