import math

try:
    number = float(input("Enter a number: "))

    if number < 0:
        raise ValueError

    result = math.sqrt(number)

except ValueError:
    print("Please enter a valid positive number.")

else:
    print("Square Root:", result)

finally:
    print("Execution complete.")