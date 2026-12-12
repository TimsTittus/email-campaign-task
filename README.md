# Email Campaign Task

## Problem Statement

Send personalised welcome emails to a list of recipients for Ziza's First Coding Round. The recipient list is maintained in a CSV file and each participant should receive an individually addressed email.

## Approach

A Python script (`send_emails.py`) reads recipient names and email addresses from `recipients.csv`, constructs a personalised `EmailMessage` for each entry, and sends them over Gmail's SMTP server using TLS.

- **`recipients.csv`** — contains `Name` and `Email ID` columns; rows with missing fields are skipped.
- **`send_emails.py`** — opens a single SMTP connection, iterates through the CSV, and logs success or failure per recipient.

## Usage

1. Set `SENDER_EMAIL` and `APP_PASSWORD` in `send_emails.py` with valid Gmail credentials (use a Gmail App Password).
2. Populate `recipients.csv` with the target recipients.
3. Run:
   ```
   python send_emails.py
   ```
