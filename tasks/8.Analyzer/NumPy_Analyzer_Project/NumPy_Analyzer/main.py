print()
print("=" * 20, "Welcome to NumPy Analyzer", "=" * 20)
print()

from data_analytics import DataAnalytics
from array_menu import array_menu
from math_menu import math_menu
from combine_menu import combine_menu
from search_menu import search_menu
from statistics_menu import statistics_menu

# One object is shared by all menu modules.
analyzer = DataAnalytics()

while True:
    print("1. Create Numpy Array")
    print("2. Perform Mathematical Operations")
    print("3. Combine and Split Arrays")
    print("4. Search, Sort and Filter Arrays")
    print("5. Compute Aggregates and Statistics")
    print("6. Exit")
    print()

    try:
        choice = int(input("Enter Your Choice = "))
    except ValueError:
        print("\nYou entered an invalid choice.")
        print("!!! Please Try Again !!!\n")
        continue

    # ------------------------------------------------------------------

    if choice == 1:
        print("\nYou Choose", "." * 8)
        print("1. Create Numpy Array\n")
        array_menu(analyzer)

    elif choice == 2:
        print("\nYou Choose", "." * 8)
        print("2. Perform Mathematical Operations\n")
        math_menu(analyzer)

    elif choice == 3:
        print("\nYou Choose", "." * 8)
        print("3. Combine and Split Arrays\n")
        combine_menu(analyzer)

    elif choice == 4:
        print("\nYou Choose", "." * 8)
        print("4. Search, Sort and Filter Arrays\n")
        search_menu(analyzer)

    elif choice == 5:
        print("\nYou Choose", "." * 8)
        print("5. Compute Aggregates and Statistics\n")
        statistics_menu(analyzer)

    elif choice == 6:
        print("\nYou Choose", "." * 8)
        print("6. Exit")
        print("***** Thank you for using The NumPy Analyzer *****")
        break

    else:
        print("\nYou entered an invalid choice.")
        print("!!! Please Try Again !!!\n")
