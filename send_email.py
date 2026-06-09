import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from config_secrets import GMAIL_ADDRESS, GMAIL_APP_PASSWORD

def send_email(subject, html_content, recipient):
    sender = GMAIL_ADDRESS
    password = GMAIL_APP_PASSWORD
    # Create the email container
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = recipient
    # Attach the HTML content
    part = MIMEText(html_content, "html")
    msg.attach(part)

    # Connect to Gmail's SMTP server and send
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.ehlo()
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, recipient, msg.as_string())
        print("Email sent successfully!")    