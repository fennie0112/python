import datetime
import time

hour = int(input("Enter hour (0-23): "))
minute = int(input("Enter minute (0-59): "))

now = datetime.datetime.now()

reminder_time = now.replace(hour=hour, minute=minute, second=0)

if reminder_time < now:
    reminder_time = reminder_time + datetime.timedelta(days=1)

seconds = (reminder_time - now).total_seconds()

print("Reminder Scheduled!")

time.sleep(seconds)

print("Reminder: Your scheduled time has arrived!")