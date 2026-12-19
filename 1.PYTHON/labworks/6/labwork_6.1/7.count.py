file = open("notes.txt", "r")

content = file.read()

words = content.split()
characters = len(content)
lines = content.splitlines()

print("Total Words:", len(words))
print("Total Characters:", characters)
print("Total Lines:", len(lines))

file.close()