from chatbackend.core.celery_app import celery_app
from chatbackend.services.notification_service import NotificationService


@celery_app.task(
    bind=True,

    autoretry_for=(Exception,),

    retry_backoff=True,

    retry_kwargs={"max_retries": 3},
)
def send_notification_task(
    self,
    sender_id,
    receiver_id,
    message,
):

    NotificationService.send_notification(
        sender_id,
        receiver_id,
        message
    )