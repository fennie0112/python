
import numpy as np


def search_sort_filter():
 
 while True:
    
    print("\n1. Search a Value")
    print("2. Sort Array")
    print("3. Filter Values")
    print("4. Go Back")

    choice = int(input("Enter Your Choice = "))


    print("\nEnter Array Elements:")
    arr = np.array(list(map(int, input().split())))

#----------------------------------------------------------------------------------------------------------------------------

    if choice == 1:

        value = int(input("Enter Value to Search = "))

        result = np.where(arr == value)

        print("Search Result =", result[0])

#----------------------------------------------------------------------------------------------------------------------------

    elif choice == 2:

        print("Sorted Array =", np.sort(arr))

#----------------------------------------------------------------------------------------------------------------------------

    elif choice == 3:

        value = int(input("Enter Value = "))

        result = arr[arr > value]

        print("Filtered Array =", result)

#----------------------------------------------------------------------------------------------------------------------------

    elif choice == 4:
            break

    else:
        print("Invalid Choice!")
