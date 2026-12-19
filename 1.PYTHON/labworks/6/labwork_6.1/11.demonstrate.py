# Creating file first

file = open("mode.txt", "w")
file.write("Python File Handling")
file.close()


# 1. Read Mode (r)

file = open("mode.txt", "r")

print("Read Mode:")
print(file.read())

file.close()


# 2. Write Mode (w)

file = open("mode.txt", "w")

file.write("Write Mode Example")

file.close()

print("\nWrite Mode Completed")


# 3. Append Mode (a)

file = open("mode.txt", "a")

file.write("\nAppend Mode Example")

file.close()

print("Append Mode Completed")


# 4. Read and Write Mode (r+)

file = open("mode.txt", "r+")

print("\nRead and Write Mode:")
print(file.read())

file.write("\nUsing r+ Mode")

file.close()


# 5. Write and Read Mode (w+)

file = open("mode.txt", "w+")

file.write("Using w+ Mode")

file.seek(0)

print("\nWrite and Read Mode:")
print(file.read())

file.close()


# 6. Append and Read Mode (a+)

file = open("mode.txt", "a+")

file.write("\nUsing a+ Mode")

file.seek(0)

print("\nAppend and Read Mode:")
print(file.read())

file.close()