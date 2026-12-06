file = open("sample.txt", "r+")   # r+ = read and write

print("Existing content:")
print(file.read())

# Move cursor to the end before writing
file.write("\nThis file was last modified by adding this sentence.")
file.close()
print("\nSentence appended successfully!")