def check_even(number):

    if type(number) != int:
        raise TypeError("Input must be an integer.")

    if number % 2 != 0:
        raise ValueError("Number is odd.")

    print("Number is even.")


try:
    number = int(input("Enter a number: "))
    check_even(number)

except (TypeError, ValueError) as e:
    print("Error:", e)