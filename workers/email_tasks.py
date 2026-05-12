from chatbackend.core.celery_app import celery_app
from chatbackend.services.email_service import EmailService


@celery_app.task(
    bind=True,

    autoretry_for=(Exception,),

    retry_backoff=True,

    retry_kwargs={"max_retries": 3},
)
def send_email_task(self, email: str):

    EmailService.send_email(email)
