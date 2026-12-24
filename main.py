# To run and test the code you need to update 4 places:
# 1. Change MY_EMAIL/MY_PASSWORD to your own details.
# 2. Go to your email provider and make it allow less secure apps.
# 3. Update the SMTP ADDRESS to match your email provider.
# 4. Update birthdays.csv to contain today's month and day.
# See the solution video in the 100 Days of Python Course for explainations.


from collections import defaultdict
from datetime import datetime
from email.message import EmailMessage
import os
import random
import smtplib
import pandas

MY_EMAIL = os.environ.get("MY_EMAIL")
MY_PASSWORD = os.environ.get("MY_PASSWORD")
SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))

if not MY_EMAIL or not MY_PASSWORD:
    raise RuntimeError("Définis MY_EMAIL et MY_PASSWORD dans l'environnement.")

today = datetime.now()
today_key = (today.month, today.day)

data = pandas.read_csv("birthdays.csv")
birthdays_by_date = defaultdict(list)
for _, row in data.iterrows():
    birthdays_by_date[(int(row["month"]), int(row["day"]))].append(row)

if today_key in birthdays_by_date:
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=30) as connection:
        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)

        for person in birthdays_by_date[today_key]:
            template_path = f"letter_templates/letter_{random.randint(1, 3)}.txt"
            with open(template_path, encoding="utf-8") as letter_file:
                contents = letter_file.read().replace("[NAME]", str(person["name"]))

            msg = EmailMessage()
            msg["From"] = MY_EMAIL
            msg["To"] = str(person["email"])
            msg["Subject"] = "Happy Birthday!"
            msg.set_content(contents)
            connection.send_message(msg)
