filename = input("Enter filename: ")

try:
    file = open(filename, "r")
    content = file.read()
    file.close()

except FileNotFoundError:
    print("File does not exist.")

else:
    print("File Content:")
    print(content)