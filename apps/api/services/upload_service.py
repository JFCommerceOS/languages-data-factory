from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

from apps.api.config import get_settings
from core.utils.files import ensure_dir
from core.utils.hashing import sha256_fileobj


async def save_upload(upload_file: UploadFile) -> tuple[str, str]:
    settings = get_settings()
    raw_dir = Path(settings.storage_root) / "raw"
    ensure_dir(raw_dir)

    source_file_id = str(uuid4())
    file_path = raw_dir / f"{source_file_id}_{upload_file.filename}"

    content = await upload_file.read()
    checksum = sha256_fileobj(content)

    file_path.write_bytes(content)
    return source_file_id, checksum
