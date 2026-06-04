import os
import smtplib      # Sending out emails, not text.  So Twilio is not needed
from dotenv import load_dotenv
load_dotenv()

class NotificationManager:
    def __init__(self):
        self.my_email = os.getenv("GOOGLE_EMAIL")
        self.my_password = os.getenv("GOOGLE_APP_PASSWORD")
        self.smtp_server = 'smtp.gmail.com'
        self.smtp_port = 587

    def send_emails(self, users, content):
        with smtplib.SMTP(self.smtp_server, self.smtp_port) as connection:
            connection.starttls()  # Secure the connection
            connection.login(user=self.my_email, password=self.my_password)

            for user in users:
                user_email = user['email']  # Sheety reads the header as user['emailAddress']
                user_name = user['firstname']   # Sheety reads the header as user['firstName']

                # Create a personalized email body
                email_body = f"Subject: Flight Club Deal Alert! ✈️\n\nHi {user_name}, \n\n{content}"

                connection.sendmail(
                    from_addr=self.my_email,
                    to_addrs=user_email,
                    msg=email_body.encode('utf-8')  # encode helps handle emojis cleanly
                )
                print(f"Notification email sent to {user_name} ({user_email})")