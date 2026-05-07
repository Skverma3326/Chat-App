from celery import Celery

# Configure broker and backend (e.g., Redis)
celery_app = Celery(
    "worker",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

@celery_app.task
def process_chat_message(user: str, message: str):
    # Perform background logic (e.g., saving to DB, sentiment analysis)
    return f"Message from {user} processed"
