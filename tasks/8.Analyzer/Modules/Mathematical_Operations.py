
import numpy as np


def mathematical_operations():

 while True:   

    print("\nPerform Mathematical Operations")
    print()

    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Dot Product")
    print("6.Matrix Multiplication")
    print("7.Go Back")

    sub_choice = int(input("Enter Your Choice = "))

#------------------------------------------------------------------------------------------------------------------

    print("\nEnter First Array:")
    arr1 = np.array(list(map(int, input().split())))

    print("\nEnter Second Array:")
    arr2 = np.array(list(map(int, input().split())))

#--------------------------------------------------------------------------------------------------------------------------

    if sub_choice == 1:
        print("Addition =", arr1 + arr2)

    elif sub_choice == 2:
        print("Subtraction =", arr1 - arr2)

    elif sub_choice == 3:
        print("Multiplication =", arr1 * arr2)

    elif sub_choice == 4:
        print("Division =", arr1 / arr2)

    elif sub_choice == 5:
        print("Dot Product =", np.dot(arr1, arr2))

    elif sub_choice == 6:
        print("Matrix Multiplication =", np.matmul(arr1, arr2))

    elif sub_choice == 7:
            break

    else:
        print("Invalid Choice!")
