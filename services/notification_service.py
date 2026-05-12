import time


class NotificationService:

    @staticmethod
    def send_notification(sender_id, receiver_id, message):

        print(
            f"""
            Notification Processing

            sender_id: {sender_id}
            receiver_id: {receiver_id}
            message: {message}
            """
        )

        # simulate external notification work
        time.sleep(5)

        print("Notification Sent")