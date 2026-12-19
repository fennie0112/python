file = None

try:
    file = open("sample.txt", "r")

    print(file.read())

except FileNotFoundError:
    print("File does not exist.")

finally:
    if file != None:
        file.close()

    print("File closed.")