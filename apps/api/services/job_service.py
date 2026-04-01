from datetime import UTC, datetime
from uuid import uuid4

from apps.api.schemas.job import JobResponse


def create_job_stub() -> JobResponse:
    return JobResponse(
        id=str(uuid4()),
        status="pending",
        created_at=datetime.now(UTC),
    )
