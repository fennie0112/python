import datetime

now = datetime.datetime.now()

print("DD-MM-YYYY:", now.strftime("%d-%m-%Y"))
print("MM/DD/YYYY:", now.strftime("%m/%d/%Y"))

print("12-hour format:", now.strftime("%I:%M:%S %p"))
print("24-hour format:", now.strftime("%H:%M:%S"))