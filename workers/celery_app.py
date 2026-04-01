from celery import Celery

from apps.api.config import get_settings

settings = get_settings()

celery_app = Celery(
    "khmer_speech_engine",
    broker=settings.redis_url,
    backend=settings.redis_url,
)

celery_app.conf.task_routes = {
    "workers.tasks.*": {"queue": "default"},
}

# Register task modules (multi-file package).
from workers.tasks import (  # noqa: E402
    audio_tasks,
    ingest_tasks,
    qa_tasks,
    segmentation_tasks,
    transcription_tasks,
)
