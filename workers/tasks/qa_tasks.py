from workers.celery_app import celery_app


@celery_app.task(name="workers.tasks.qa.route_segments")
def route_segments(source_file_id: str) -> dict[str, str]:
    return {"source_file_id": source_file_id, "status": "qa_routed"}
