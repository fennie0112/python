
import numpy as np


def combine_split():

  while True:  

    print("\n1. Combine Arrays")
    print("2. Split Arrays")
    print("3. Go Back")

    choice = int(input("Enter Your Choice = "))

#---------------------------------------------------------------------------------------------------------------
   

    if choice == 1:

        print("\nEnter First Array:")
        arr1 = np.array(list(map(int, input().split())))

        print("Enter Second Array:")
        arr2 = np.array(list(map(int, input().split())))

        result = np.concatenate((arr1, arr2))

        print("Combined Array =", result)

#---------------------------------------------------------------------------------------------------------------
   

    elif choice == 2:

        print("\nEnter Array Elements:")
        arr = np.array(list(map(int, input().split())))

        parts = int(input("Enter Number of Parts = "))

        result = np.array_split(arr, parts)

        print("Split Arrays =", result)


 #---------------------------------------------------------------------------------------------------------------
   

    if choice == 3:
        break

    else:
        print("Invalid Choice!")
