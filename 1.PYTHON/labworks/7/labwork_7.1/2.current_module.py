import time

current_time = time.localtime()

print("Current Time:", time.strftime("%H:%M:%S", current_time))

print("Seconds since epoch:", time.time())