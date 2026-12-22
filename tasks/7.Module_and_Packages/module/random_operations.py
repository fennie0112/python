import random
import string

def generate_random_numbers():

    start = int(input("Enter starting number: "))
    end = int(input("Enter ending number: "))

    print("Random Number =", random.randint(start, end))

#----------------------------------------------------------------------------------------    

def generate_random_strings():

    length = int(input("Enter string length: "))
    characters = string.ascii_letters
    result = ""

    for i in range(length):
        result = result + random.choice(characters)

    print("Random String =", result)

#------------------------------------------------------------------------------------------    

def create_random_password():

    length = int(input("Enter password length: "))
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""
    
    for i in range(length):
        password = password + random.choice(characters)
    print("Random Password =", password)

#--------------------------------------------------------------------------------------------

def generate_otp():
    otp = ""
    for i in range(6):
        otp = otp + str(random.randint(0, 9))
    print("Your OTP =", otp)

#-----------------------------------------------------------------------------------------------

def random_menu():
    while True:
        print("\n********** Random Data Generation **********")
        print("1.Generate Random Numbers")
        print("2.Generate Random Strings")
        print("3.Create random passwords")
        print("4.Generate Random OTP")
        print("5.Back to main menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            generate_random_numbers()
        elif choice == "2":
            generate_random_strings()
        elif choice == "3":
            create_random_password()
        elif choice == "4":
            generate_otp()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")
