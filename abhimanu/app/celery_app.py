from celery import Celery

celery = Celery(
    "abhimanyu",
    broker="sqla+sqlite:///./abhimanyu.db",
    backend="db+sqlite:///./abhimanyu.db",
    include=["app.tasks"]
)

celery.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    worker_pool='solo' # Essential for Windows stability
)