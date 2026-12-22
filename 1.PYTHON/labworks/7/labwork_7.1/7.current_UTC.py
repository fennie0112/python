import datetime

utc_time = datetime.datetime.now(datetime.timezone.utc)

local_time = datetime.datetime.now()

print("UTC Time:", utc_time)
print("Local Time:", local_time)