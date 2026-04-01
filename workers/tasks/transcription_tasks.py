from workers.celery_app import celery_app


@celery_app.task(name="workers.tasks.transcription.transcribe_segments")
def transcribe_segments(source_file_id: str) -> dict[str, str]:
    return {"source_file_id": source_file_id, "status": "transcribed"}
