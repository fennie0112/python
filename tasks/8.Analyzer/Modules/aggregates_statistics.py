
import numpy as np


def aggregates_statistics():

    while True:

        print("\n1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")
        print("6. Go Back")
        

        choice = int(input("Enter Your Choice = "))

        print("\nEnter Array Elements:")
        arr = np.array(list(map(int, input().split())))

        if choice == 1:
            print("Sum =", np.sum(arr))

        elif choice == 2:
            print("Mean =", np.mean(arr))

        elif choice == 3:
            print("Median =", np.median(arr))

        elif choice == 4:
            print("Standard Deviation =", np.std(arr))

        elif choice == 5:
            print("Variance =", np.var(arr))


        elif choice == 6:
            break

        else:
            print("Invalid Choice!")
