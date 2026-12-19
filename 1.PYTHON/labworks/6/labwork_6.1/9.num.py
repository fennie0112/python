word = input("Enter word to search: ")

file = open("sample.txt", "r")

line_number = 0
found = False

for line in file:
    line_number = line_number + 1

    if word in line:
        print("Word found at line:", line_number)
        found = True

if found == False:
    print("Word not found.")

file.close()