import datetime

date1 = datetime.date(2026, 1, 1)
date2 = datetime.date(2026, 1, 10)

difference = date2 - date1

print("Days between two dates:", difference.days)

today = datetime.date.today()

new_date = today + datetime.timedelta(days=7)

print("Date after 7 days:", new_date)