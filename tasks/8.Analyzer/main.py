print()
print("="*20,"Wellcome to Numpy Analyzer","="*20)
print()

import numpy as np

while True:
    print("1.Create Numpy Array")
    print("2.Perform Mathematicl Operations")
    print("3.Combine and Split Arrays")
    print("4.Search, Sort and Filter Arrays")
    print("5.Compute Aggregates and Statistic")
    print("6.Exit")
    print()


    choice  = int(input("Enter Your Choice = "))

#----------------------------------------------------------------------------------------------------------------------


    if(choice==1):
        print("\nYou Choose","."*8)
        print("1.Create Numpy Array")
        print()

    elif(choice==2):
        print("\nYou Choose","."*8)
        print("2.Perform Mathematicl Operations")
        print()

    elif(choice==3):
        print("\nYou Choose","."*8)
        print("3.Combine and Split Arrays")
        print()

    elif(choice==4):
        print("\nYou Choose","."*8) 
        print("4.Search, Sort and Filter Arrays")
        print()


    elif(choice==5):
        print("\nYou Choose","."*8) 
        print("5.Compute Aggregates and Statistic")
        print()

    elif(choice==6):
          print("\nYou Choose","."*8) 
          print("6.Exit")
          print("*****Thank you for using The Numpy Analyzer*****")
          break

    else:
            print("\nYou entered invalid choice")
            print("!!!Please Try Again!!!")
            print()