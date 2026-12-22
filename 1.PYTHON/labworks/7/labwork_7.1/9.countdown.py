import time

seconds = int(input("Enter seconds: "))

while seconds > 0:
    print("Time Remaining:", seconds, "seconds")
    time.sleep(1)
    seconds = seconds - 1

print("Time's Up!")