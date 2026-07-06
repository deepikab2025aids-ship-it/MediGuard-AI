import sqlite3
import schedule
import time
from datetime import datetime
from plyer import notification


conn = sqlite3.connect("medication.db")

cursor = conn.cursor()


def check_reminder():

    current_time = datetime.now().strftime("%H:%M")

    cursor.execute(
        "SELECT medicine, reminder_time FROM reminders"
    )

    reminders = cursor.fetchall()


    for medicine, reminder_time in reminders:

        if reminder_time[:5] == current_time:

            notification.notify(
                title="💊 MediGuard Reminder",
                message=f"Take {medicine}",
                timeout=10
            )


schedule.every(1).minutes.do(check_reminder)


while True:
    schedule.run_pending()
    time.sleep(1)