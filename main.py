import json
import schedule
import time
import logging
from build_email import build_email
from send_email import send_email
# Set up logging to a file
logging.basicConfig(
    filename="digest.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
def send_digest():
    try:
        config = json.load(open("config.json"))
        html = build_email(config)
        open("preview.html", "w", encoding="utf-8").write(html)
        send_email(
            subject="Your Morning News Digest",
            html_content=html,
            recipient=config["recipient_email"]
        )
        logging.info("Digest sent successfully!")
    except Exception as e:
        logging.error(f"Failed to send digest: {e}")
        print(f"Error: {e}")
# Schedule it every day at 8am
schedule.every().day.at("08:00").do(send_digest)
print("Scheduler running... digest will send at 08:00 daily")
# Also send one immediately when you first run it
send_digest()
while True:
    schedule.run_pending()
    time.sleep(60)        