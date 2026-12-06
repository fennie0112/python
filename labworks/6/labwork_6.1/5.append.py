file = open("notes.txt", "a")   # "a" mode = append
file.write("Line 4: Python supports multiple modes of file handling.\n")
file.close()
print("Line appended successfully!")