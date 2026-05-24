import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr


def send_email(email: str):
    sender_email = "YOUR EMAIL"
    sender_name = "SENDER NAME"
    receiver_email = email
    password = "YOUR PASSWORD"

    message = MIMEMultipart("alternative")
    message["Subject"] = "ENTER SUBJECT"
    message["From"] = formataddr((sender_name, sender_email))
    message["To"] = receiver_email

    html = f"""
            HTML CODE | MESSAGE
            """

    message.attach(MIMEText(html, "html"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, message.as_string())
