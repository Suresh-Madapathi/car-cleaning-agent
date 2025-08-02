import smtplib
import schedule
import time
from scheduler import get_tomorrows_appointments

def send_reminders():
    for name, phone, appt_time in get_tomorrows_appointments():
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login("your_email@gmail.com", "APP_PASSWORD")
        server.sendmail(
            "your_email@gmail.com",
            "customer@example.com",
            f"Subject: Reminder\n\nHi {name}, your appointment is at {appt_time}"
        )

# Run daily at 9 AM
schedule.every().day.at("09:00").do(send_reminders)

while True:
    schedule.run_pending()
    time.sleep(60)