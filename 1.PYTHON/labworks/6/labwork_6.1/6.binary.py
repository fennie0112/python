# Open in binary read mode
file = open("sample.txt", "rb")
content = file.read()
print("Binary content:")
print(content)
file.close()