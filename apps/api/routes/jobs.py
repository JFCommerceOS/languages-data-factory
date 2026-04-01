from fastapi import APIRouter

from apps.api.schemas.job import JobResponse
from apps.api.services.job_service import create_job_stub

router = APIRouter()


@router.get("/{job_id}", response_model=JobResponse)
def get_job(job_id: str) -> JobResponse:
    _ = job_id
    return create_job_stub()
