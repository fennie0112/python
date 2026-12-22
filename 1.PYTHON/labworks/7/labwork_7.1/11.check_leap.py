import datetime

year = int(input("Enter year: "))

try:
    date = datetime.date(year, 2, 29)
    print(year, "is a Leap Year")

except ValueError:
    print(year, "is not a Leap Year")