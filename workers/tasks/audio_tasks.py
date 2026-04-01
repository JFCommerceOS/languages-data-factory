from workers.celery_app import celery_app


@celery_app.task(name="workers.tasks.audio.standardize_audio")
def standardize_audio(source_file_id: str) -> dict[str, str]:
    return {"source_file_id": source_file_id, "status": "audio_standardized"}
