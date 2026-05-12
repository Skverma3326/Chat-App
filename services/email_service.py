import time

class EmailService:

    @staticmethod
    def send_email(email: str):

        print(f"Sending email to {email}")

        time.sleep(10)

        print("Email sent")