from workers.celery_app import celery_app


@celery_app.task(name="workers.tasks.segmentation.segment_audio")
def segment_audio(source_file_id: str) -> dict[str, str]:
    return {"source_file_id": source_file_id, "status": "segmented"}
