from workers.celery_app import celery_app


@celery_app.task(name="workers.tasks.ingest.process_source")
def process_source(source_file_id: str) -> dict[str, str]:
    return {"source_file_id": source_file_id, "status": "ingested"}
