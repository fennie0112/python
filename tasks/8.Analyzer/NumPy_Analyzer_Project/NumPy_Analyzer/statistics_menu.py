import numpy as np


def statistics_menu(analyzer):
    if analyzer.get_array() is None:
        print("Please create an array first using option 1.")
        return

    print("\nOriginal Array:")
    print(analyzer.get_array())

    print("\nChoose an operation:")
    print("1. Sum")
    print("2. Mean")
    print("3. Median")
    print("4. Standard Deviation")
    print("5. Variance")
    print("6. Minimum")
    print("7. Maximum")
    print("8. Percentile")
    print("9. Correlation Coefficient")

    try:
        choice = int(input("Enter your choice: "))

        if choice in [1, 2, 3, 4, 5, 6, 7]:
            print("\nResult:", analyzer.aggregate(choice))

        elif choice == 8:
            value = float(input("Enter percentile (0 to 100): "))
            print("\nPercentile:", analyzer.percentile(value))

        elif choice == 9:
            if analyzer.get_array().ndim != 1:
                print("Correlation requires the current array to be 1D.")
                return

            total = len(analyzer.get_array())
            values = list(map(float, input(
                "Enter " + str(total) +
                " elements for the second 1D array: "
            ).split()))

            if len(values) != total:
                print("Please enter exactly", total, "elements.")
                return

            second_array = np.array(values)
            print("\nSecond Array:")
            print(second_array)
            print("\nCorrelation Coefficient:")
            print(analyzer.correlation(second_array))

        else:
            print("Invalid choice.")

    except ValueError as error:
        print("Input or operation error:", error)
    except Exception as error:
        print("Something went wrong:", error)
