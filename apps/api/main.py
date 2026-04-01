from fastapi import FastAPI

from apps.api.routes.health import router as health_router
from apps.api.routes.jobs import router as jobs_router
from apps.api.routes.uploads import router as uploads_router

app = FastAPI(
    title="Khmer Speech Data Engine",
    version="0.1.0",
    description="Starter API for Khmer dataset ingestion and review.",
)

app.include_router(health_router, prefix="/health", tags=["health"])
app.include_router(uploads_router, prefix="/uploads", tags=["uploads"])
app.include_router(jobs_router, prefix="/jobs", tags=["jobs"])
