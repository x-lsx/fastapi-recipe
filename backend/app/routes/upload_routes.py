import uuid
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from fastapi.responses import JSONResponse

from ..core.config import settings, BASE_DIR
from ..utils.dependencies import get_current_user
from ..models.user import User

router = APIRouter(prefix="/api/upload", tags=["upload"])

ALLOWED_CONTENT_TYPES = {"image/jpeg", "image/png", "image/webp", "image/gif"}
EXT_MAP = {
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
    "image/gif": ".gif",
}
MAX_SIZE_MB = 5


@router.post("/image")
async def upload_image(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
):
    """Загрузка изображения (рецепт или шаг). Возвращает URL для вставки."""
    if not file.content_type or file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Разрешены только изображения: JPEG, PNG, WebP, GIF",
        )
    content = await file.read()
    if len(content) > MAX_SIZE_MB * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail=f"Размер файла не должен превышать {MAX_SIZE_MB} МБ",
        )
    ext = EXT_MAP.get(file.content_type, ".jpg")
    name = f"{uuid.uuid4().hex}{ext}"
    upload_root = BASE_DIR / settings.UPLOAD_DIR / "images"
    upload_root.mkdir(parents=True, exist_ok=True)
    path = upload_root / name
    path.write_bytes(content)
    relative = f"/uploads/images/{name}"
    return JSONResponse(content={"url": relative})
