file = open("sample.txt", "r+")

print("Old Content:")
print(file.read())

file.seek(0, 2)

file.write("\nThis file was last modified by adding this sentence.")

file.close()

print("\nFile updated successfully.")