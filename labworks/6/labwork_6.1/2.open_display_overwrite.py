file = open("sample.txt", "r")

print("Old Content:")
print(file.read())

file.close()


file = open("sample.txt", "w")

file.write("Learning file handling in Python is fun!")

file.close()

print("\nNew content written successfully.")