# Read from source.txt
source = open("source.txt", "r")
content = source.read()
source.close()

# Write to backup.txt
backup = open("backup.txt", "w")
backup.write(content)
backup.close()

print("File copied successfully from source.txt to backup.txt!")