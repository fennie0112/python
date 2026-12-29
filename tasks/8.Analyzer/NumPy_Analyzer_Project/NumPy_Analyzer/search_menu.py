def search_menu(analyzer):
    if analyzer.get_array() is None:
        print("Please create an array first using option 1.")
        return

    print("Choose an option:")
    print("1. Search a value")
    print("2. Sort the array")
    print("3. Filter values")

    try:
        choice = int(input("Enter your choice: "))
        print("\nOriginal Array:")
        print(analyzer.get_array())

        if choice == 1:
            value = float(input("Enter value to search: "))
            result = analyzer.search_value(value)

            if len(result[0]) == 0:
                print("Value not found.")
            else:
                print("Value found at index/indices:")
                print(result)

        elif choice == 2:
            print("1. Ascending")
            print("2. Descending")
            order = int(input("Choose sorting order: "))

            if order not in [1, 2]:
                print("Invalid sorting choice.")
                return

            print("\nSorted Array:")
            print(analyzer.sort_array(order))
            print("(Sorting is applied along the last axis.)")

        elif choice == 3:
            value = float(input("Enter comparison value: "))
            print("1. Greater than (>)")
            print("2. Less than (<)")
            print("3. Equal to (==)")
            print("4. Greater than or equal to (>=)")
            print("5. Less than or equal to (<=)")
            condition = int(input("Choose condition: "))

            print("\nFiltered Values:")
            print(analyzer.filter_array(value, condition))

        else:
            print("Invalid choice.")

    except ValueError as error:
        print("Input or operation error:", error)
    except Exception as error:
        print("Something went wrong:", error)
