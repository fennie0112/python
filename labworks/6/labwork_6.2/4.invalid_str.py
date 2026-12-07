name = "Python"

try:
    print(name[10])

except IndexError:
    print("String index does not exist.")

else:
    print("Character found successfully.")