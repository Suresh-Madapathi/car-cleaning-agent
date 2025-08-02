import sqlite3
from datetime import datetime

def notify_operator(name, time):
    print(f"📢 Operator Alert: {name} booked for {time}")

def get_tomorrows_appointments():
    conn = sqlite3.connect("../data/appointments.db")
    cursor = conn.cursor()
    tomorrow = (datetime.now() + timedelta(days=1)).strftime("%B %d at %I %p")
    return cursor.execute("SELECT * FROM bookings WHERE time=?", (tomorrow,)).fetchall()