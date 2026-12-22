import datetime
import math
import random
import time
import uuid

#-------------------------------------------------------------------------------------

def explore_attributes():
    while True:
        print("\n********** Explore Module Attributes **********")
        print("1.datetime module")
        print("2.math module")
        print("3.random module")
        print("4.time module")
        print("5.uuid module")
        print("6.Back to main menu")

        choice = input("Enter your choice: ")

#---------------------------------------------------------------------------------------        

        if choice == "1":

            print(dir(datetime))


        elif choice == "2":

            print(dir(math))


        elif choice == "3":

            print(dir(random))


        elif choice == "4":

            print(dir(time))


        elif choice == "5":

            print(dir(uuid))


        elif choice == "6":
            break
        
        else:
            print("Invalid choice.")
