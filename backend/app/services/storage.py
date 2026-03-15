import os
import re
import uuid
from pathlib import Path
from typing import Optional
from app.core.config import settings


def sanitize_filename(filename: str) -> str:
    """Sanitize a filename by removing dangerous characters."""
    filename = re.sub(r"[^\w\-_\. ]", "_", filename)
    filename = filename.strip(". ")
    return filename[:255] or "file"


def get_storage_path(subdir: str, filename: str) -> str:
    """Get absolute local storage path."""
    base = Path(settings.STORAGE_LOCAL_PATH).resolve()
    path = base / subdir / sanitize_filename(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    return str(path)


def get_public_url(storage_path: str) -> str:
    """Convert a local storage path to a public URL path."""
    base = str(Path(settings.STORAGE_LOCAL_PATH).resolve())
    relative = storage_path.replace(base, "").lstrip("/")
    return f"/storage/{relative}"


def generate_asset_filename(prefix: str, extension: str) -> str:
    return f"{prefix}_{uuid.uuid4().hex[:8]}.{extension}"


class StorageService:
    """Abstraction layer for file storage. Supports local and S3."""

    def get_path(self, subdir: str, filename: str) -> str:
        if settings.STORAGE_BACKEND == "s3":
            raise NotImplementedError("S3 storage not yet implemented")
        return get_storage_path(subdir, filename)

    def get_url(self, storage_path: str) -> str:
        if settings.STORAGE_BACKEND == "s3":
            raise NotImplementedError("S3 storage not yet implemented")
        return get_public_url(storage_path)

    def delete(self, storage_path: str) -> bool:
        try:
            if os.path.exists(storage_path):
                os.remove(storage_path)
            return True
        except OSError:
            return False


storage_service = StorageService()
