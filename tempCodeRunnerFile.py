import json
from build_email import build_email
from send_email import send_email
config = json.load(open("config.json"))
# Build the HTML
html = build_email(config)
# Save preview as before
open("preview.html", "w", encoding="utf-8").write(html)
# Send the email
send_email(
    subject="Your Morning News Digest",
    html_content=html,
    recipient=config["recipient_email"]
)