import os
import ssl
import smtplib
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path
from email.message import EmailMessage

sender = os.environ["MAIL_ADDRESS"]
password = os.environ["MAIL_PASSWORD"]
recipient = os.environ["MAIL_TO"]

news = Path("news.txt").read_text(encoding="utf-8")

if not news.strip():
    raise ValueError("ニュースが生成されていません")

today = datetime.now(ZoneInfo("Asia/Tokyo"))

message = EmailMessage()
message["Subject"] = f"Daily News | {today:%Y/%m/%d}"
message["From"] = sender
message["To"] = recipient
message.set_content(news)

with smtplib.SMTP_SSL(
    "smtp.gmail.com",
    465,
    context=ssl.create_default_context(),
    timeout=30
) as smtp:
    smtp.login(sender, password)
    smtp.send_message(message)