from Modules.Create_Numpy_array import Create_Numpy_array
from Modules.indexing_slicing import indexing_slicing
from Modules.Mathematical_Operations import mathematical_operations
from Modules.combine_split import combine_split
from Modules.search_sort_filter import search_sort_filter
from Modules.aggregates_statistics import aggregates_statistics

#---------------------------------------------------------------------------------------------------------------------------

print()
print("="*20,"Wellcome to Numpy Analyzer","="*20)
print()

import numpy as np

#----------------------------------------------------------------------------------------------------------------------

while True:

    print()
    print("1.Create Numpy Array")
    print("2.Indexing and Slicing Arrays")
    print("3.Perform Mathematical Operations")
    print("4.Combine and Split Arrays")
    print("5.Search, Sort and Filter Arrays")
    print("6.Compute Aggregates and Statistic")
    print("7.Exit")
    print()


    choice  = int(input("Enter Your Choice = "))

#----------------------------------------------------------------------------------------------------------------------


    if(choice==1):
         
         Create_Numpy_array()

#--------------------------------------------------------------------------------------------------------------------------


    elif(choice==2):

       indexing_slicing()


#--------------------------------------------------------------------------------------------------------------------------

    elif(choice==3):
         
        mathematical_operations()


#--------------------------------------------------------------------------------------------------------------------------
    
    elif(choice==4):
        
        combine_split()


#--------------------------------------------------------------------------------------------------------------------------
   
    elif(choice==5):
        
        search_sort_filter()

        
#--------------------------------------------------------------------------------------------------------------------------

    elif(choice==6):
       
       aggregates_statistics()

#--------------------------------------------------------------------------------------------------------------------------


    elif(choice==7):
          print("\nYou Choose","."*8) 
          print("7.Exit")
          print("*****Thank you for using The Numpy Analyzer*****")
          break
    
#--------------------------------------------------------------------------------------------------------------------------

    else:
            print("\nYou entered invalid choice")
            print("!!!Please Try Again!!!")
            print()