import numpy as np


def combine_menu(analyzer):
    if analyzer.get_array() is None:
        print("Please create an array first using option 1.")
        return

    print("Choose an option:")
    print("1. Combine Arrays")
    print("2. Split Array")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            current = analyzer.get_array()

            if current.ndim == 0:
                print("Please use an array with at least one dimension.")
                return

            shape = list(current.shape)
            total = int(np.prod(shape))
            values = list(map(float, input(
                "Enter " + str(total) +
                " elements for another array to combine: "
            ).split()))

            if len(values) != total:
                print("Please enter exactly", total, "elements.")
                return

            second_array = np.array(values).reshape(current.shape)

            if all(value.is_integer() for value in values):
                second_array = second_array.astype(int)

            print("\nOriginal Array:")
            print(current)
            print("\nSecond Array:")
            print(second_array)
            print("\nCombined Array (Vertical/Axis 0):")
            print(analyzer.concatenate(second_array, axis=0))

        elif choice == 2:
            number = int(input("Into how many parts do you want to split? "))
            if number <= 0:
                print("Number of parts must be greater than zero.")
                return

            parts = analyzer.split_array(number)
            print("\nSplit Arrays:")
            for part_number, part in enumerate(parts, start=1):
                print("\nPart", part_number)
                print(part)

        else:
            print("Invalid choice.")

    except ValueError as error:
        print("Input or operation error:", error)
    except Exception as error:
        print("Something went wrong:", error)
