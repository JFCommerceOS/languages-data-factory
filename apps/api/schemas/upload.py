from pydantic import BaseModel


class UploadResponse(BaseModel):
    source_file_id: str
    job_id: str
    filename: str
