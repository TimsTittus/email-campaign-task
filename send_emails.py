import csv
import smtplib
from email.message import EmailMessage

SENDER_EMAIL = "SENDER_EMAIL"
APP_PASSWORD = "GMAIL_APP_PASSWORD"

CSV_FILE = "recipients.csv"
SUBJECT = "Welcome to Ziza's First Coding Round!"

def build_message(name, recipient_email):
    msg = EmailMessage()
    msg["Subject"] = SUBJECT
    msg["From"] = SENDER_EMAIL
    msg["To"] = recipient_email
    msg.set_content(
        f"""Dear {name},

Welcome to Ziza's First Coding Round!

We are excited to have you participate. Best of luck!

Regards,
Team Ziza
"""
    )
    return msg

def main():

    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)

        with open(CSV_FILE, "r", newline="", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                name = row["Name"].strip()
                email = row["Email ID"].strip()
                if not name or not email:
                    continue
                try:
                    server.send_message(build_message(name, email))
                    print(f"sent -> {name} <{email}>")
                except Exception as e:
                    print(f"FAILED -> {name} <{email}>: {e}")

    print("Done.")

if __name__ == "__main__":
    main()