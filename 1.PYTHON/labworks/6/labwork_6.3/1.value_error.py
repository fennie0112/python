number = int(input("Enter a number: "))

if number < 0:
    raise ValueError("Negative number is not allowed.")

print("Number:", number)