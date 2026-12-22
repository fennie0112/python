import datetime

date_string = input("Enter date (YYYY-MM-DD): ")

date = datetime.datetime.strptime(date_string, "%Y-%m-%d")

day = date.strftime("%A")

print("Day of the Week:", day)