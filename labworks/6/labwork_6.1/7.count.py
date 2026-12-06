file = open("sample.txt", "r")
content = file.read()

# Count characters
char_count = len(content)

# Count words
word_count = len(content.split())

# Count lines
file.seek(0)          # go back to start of file
line_count = len(file.readlines())

file.close()

print("Total Characters:", char_count)
print("Total Words:", word_count)
print("Total Lines:", line_count)