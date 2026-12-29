import numpy as np


def math_menu(analyzer):
    if analyzer.get_array() is None:
        print("Please create an array first using option 1.")
        return

    print("Choose a mathematical operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Dot Product")
    print("6. Matrix Multiplication")

    try:
        choice = int(input("Enter your choice: "))

        if choice not in [1, 2, 3, 4, 5, 6]:
            print("Invalid choice.")
            return

        if choice in [5, 6]:
            if analyzer.get_array().ndim != 2:
                print("The current array must be 2D for this operation.")
                return

            rows = int(input("Enter rows for second array: "))
            columns = int(input("Enter columns for second array: "))
            shape = (rows, columns)
        else:
            shape = analyzer.get_array().shape

        total = int(np.prod(shape))
        values = list(map(float, input(
            "Enter " + str(total) + " elements for the second array: "
        ).split()))

        if len(values) != total:
            print("Please enter exactly", total, "elements.")
            return

        second_array = np.array(values).reshape(shape)

        if all(value.is_integer() for value in values):
            second_array = second_array.astype(int)

        print("\nOriginal Array:")
        print(analyzer.get_array())
        print("\nSecond Array:")
        print(second_array)

        result = analyzer.mathematical_operation(second_array, choice)

        print("\nResult:")
        print(result)

    except ValueError as error:
        print("Input or operation error:", error)
    except ZeroDivisionError as error:
        print(error)
    except Exception as error:
        print("Something went wrong:", error)
