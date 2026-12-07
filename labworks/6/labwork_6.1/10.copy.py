file = open("source.txt", "r")

content = file.read()

file.close()


file = open("backup.txt", "w")

file.write(content)

file.close()

print("File copied successfully.")