from uuid import uuid4

from fastapi import APIRouter, File, UploadFile

from apps.api.schemas.upload import UploadResponse
from apps.api.services.upload_service import save_upload

router = APIRouter()


@router.post("", response_model=UploadResponse)
async def upload_media(file: UploadFile = File(...)) -> UploadResponse:
    source_file_id, _checksum = await save_upload(file)
    return UploadResponse(
        source_file_id=source_file_id,
        job_id=str(uuid4()),
        filename=file.filename or "unknown",
    )
