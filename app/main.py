from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters
import sqlite3
import scheduler

# Initialize database
conn = sqlite3.connect("../data/appointments.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS bookings (name TEXT, phone TEXT, time TEXT)")

async def start(update: Update, context):
    await update.message.reply_text(
        "🚗 Welcome! When would you like your car cleaned? (e.g., 'June 25 at 2 PM')"
    )

async def handle_booking(update: Update, context):
    user_time = update.message.text
    user = update.effective_user
    
    # Save to database
    cursor.execute(
        "INSERT INTO bookings VALUES (?, ?, ?)",
        (user.full_name, str(user.id), user_time)
    )
    conn.commit()
    
    await update.message.reply_text(f"✅ Booked for {user_time}!")
    scheduler.notify_operator(user.full_name, user_time)

if __name__ == "__main__":
    bot = Application.builder().token("8115692734:AAEMsCWoDjKvbNxglmqcRVBHpIKI--yoLwg").build()
    bot.add_handler(CommandHandler("start", start))
    bot.add_handler(MessageHandler(filters.TEXT, handle_booking))
    bot.run_polling()