
import numpy as np


def Create_Numpy_array():

 while True:

    print("\n1. Create 1D Array")
    print("2. Create 2D Array")
    print("3. Create 3D Array")
    print("4. Go Back")

    choice = int(input("Enter Your Choice = "))

 #-----------------------------------------------------------------------------------------------------------   

    if choice == 1:

        a = input("Enter Elements: ").split()
        arr = np.array(a, dtype=int)

        print("1D Array =", arr)

#-----------------------------------------------------------------------------------------------------------   


    elif choice == 2:

        a = input("Enter First Row: ").split()
        b = input("Enter Second Row: ").split()

        arr = np.array([a, b], dtype=int)

        print("2D Array =\n", arr)

#-----------------------------------------------------------------------------------------------------------   


    elif choice == 3:

        a = input("Enter First Row: ").split()
        b = input("Enter Second Row: ").split()
        c = input("Enter Third Row: ").split()
        d = input("Enter Fourth Row: ").split()

        arr = np.array([[a, b], [c, d]], dtype=int)

        print("3D Array =\n", arr)

#-----------------------------------------------------------------------------------------------------------   


    elif choice==4:
       break

    else:
       print("You Entered Invalid Choices")
       print("!!!Please Try Again!!!")

    
