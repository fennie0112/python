import numpy as np


def array_menu(analyzer):
    print("Select the type of array to create:")
    print("1. 1D Array")
    print("2. 2D Array")
    print("3. 3D Array")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            size = int(input("Enter number of elements: "))
            shape = (size,)

        elif choice == 2:
            rows = int(input("Enter number of rows: "))
            columns = int(input("Enter number of columns: "))
            shape = (rows, columns)

        elif choice == 3:
            layers = int(input("Enter number of layers: "))
            rows = int(input("Enter number of rows: "))
            columns = int(input("Enter number of columns: "))
            shape = (layers, rows, columns)

        else:
            print("Invalid choice.")
            return

        if any(number <= 0 for number in shape):
            print("Array dimensions must be greater than zero.")
            return

        total = int(np.prod(shape))
        values = list(map(float, input(
            "Enter " + str(total) + " elements separated by space: "
        ).split()))

        if len(values) != total:
            print("Please enter exactly", total, "elements.")
            return

        array = analyzer.create_array(shape, values)

        # Convert to integers when all entered values are whole numbers.
        if all(value.is_integer() for value in values):
            array = array.astype(int)
            analyzer.set_array(array)

        print("\nArray created successfully:")
        print(analyzer.get_array())
        print(Data_info(analyzer.get_array()))

        while True:
            print("\nChoose an operation:")
            print("1. Indexing")
            print("2. Slicing")
            print("3. Go Back")

            operation = int(input("Enter your choice: "))

            if operation == 1:
                indexes = input(
                    "Enter index for each dimension separated by comma: "
                ).split(",")
                indexes = [int(index.strip()) for index in indexes]

                if len(indexes) != analyzer.get_array().ndim:
                    print("Enter", analyzer.get_array().ndim, "indexes.")
                    continue

                print("Selected Element:", analyzer.indexing(indexes))

            elif operation == 2:
                ranges = []
                for axis in range(analyzer.get_array().ndim):
                    value = input(
                        "Enter range for dimension " + str(axis + 1) +
                        " (start:end): "
                    )
                    start, end = value.split(":")
                    ranges.append((int(start), int(end)))

                print("\nSliced Array:")
                print(analyzer.slicing(ranges))

            elif operation == 3:
                break

            else:
                print("Invalid choice. Please try again.")

    except ValueError as error:
        print("Input or operation error:", error)
    except Exception as error:
        print("Something went wrong:", error)


def Data_info(array):
    from data_analytics import DataAnalytics
    return DataAnalytics.array_information(array)
