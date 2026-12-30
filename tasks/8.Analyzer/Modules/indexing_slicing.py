
import numpy as np


def indexing_slicing():
 
 while True:

    print("\n1. Indexing")
    print("2. Slicing")
    print("3. Go Back")

    choice = int(input("Enter Your Choice = "))

    print("\nEnter Array Elements:")
    arr = np.array(list(map(int, input().split())))

    print("Array =", arr)

#--------------------------------------------------------------------------------------------------------------------------------   

    if choice == 1:

        index = int(input("Enter Index = "))
        print("Element =", arr[index])

#--------------------------------------------------------------------------------------------------------------------------------        

    elif choice == 2:

        start = int(input("Enter Start Index = "))
        end = int(input("Enter End Index = "))

        print("Sliced Array =", arr[start:end])

#--------------------------------------------------------------------------------------------------------------------------------        

    elif choice == 3:
            break

    else:
        print("Invalid Choice!")
