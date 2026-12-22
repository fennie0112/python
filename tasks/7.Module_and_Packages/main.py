from module.datetime_operations import datetime_menu
from module.mathematical_operations import mathematical_menu
from module.random_operations import random_menu
from module.unique_identifiers import unique_id_menu
from module.file_operations import file_menu
from module.module_attributes import explore_attributes

#---------------------------------------------------------------------------

def main():
    while True:
        print("\nChoose an option:")
        print("1.DateTime and Time operations")
        print("2.Mathematical Operations")
        print("3.Random Data Generation")
        print("4.Generate Unique Identifiers")
        print("5.File Operations")
        print("6.Explore Module Attributes")
        print("7.Exit")

        choice = input("Enter your choice: ")

#------------------------------------------------------------------------------

        if choice == "1":

            datetime_menu()


        elif choice == "2":

            mathematical_menu()


        elif choice == "3":

            random_menu()


        elif choice == "4":

            unique_id_menu()


        elif choice == "5":

            file_menu()


        elif choice == "6":

            explore_attributes()


        elif choice == "7":
            print("Thank you for using the program!")
            break


        else:
            print("Invalid choice. Please try again.")
            

if __name__ == "__main__":
    main()
