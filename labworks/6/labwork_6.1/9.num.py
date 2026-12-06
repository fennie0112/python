word = input("Enter the word to search: ")

file = open("sample.txt", "r")
lines = file.readlines()
file.close()

found = False
for i, line in enumerate(lines, start=1):
    if word.lower() in line.lower():
        print(f"Found on line {i}: {line.strip()}")
        found = True

if not found:
    print("Word not found in the file.")