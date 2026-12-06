# Read the existing file
file = open("sample.txt", "r")
print("Original content:")
print(file.read())
file.close()

# Overwrite the file
file = open("sample.txt", "w")
file.write("Learning file handling in Python is fun!")
file.close()
print("\nFile has been overwritten successfully!")