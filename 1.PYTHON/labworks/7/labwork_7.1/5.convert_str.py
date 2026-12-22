import datetime

date_string = "2024-01-01"

date_object = datetime.datetime.strptime(date_string, "%Y-%m-%d")

print("Datetime Object:", date_object)

new_string = date_object.strftime("%Y-%m-%d %H:%M:%S")

print("String:", new_string)