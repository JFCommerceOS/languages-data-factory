from datetime import datetime

from pydantic import BaseModel


class JobResponse(BaseModel):
    id: str
    status: str
    created_at: datetime
