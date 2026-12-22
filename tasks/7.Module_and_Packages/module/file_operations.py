def create_file():

    filename = input("Enter file name: ")

    file = open(filename, "w")
    file.close()

    print("File created successfully.")

#-----------------------------------------------------------------------------------------   

def write_file():

    filename = input("Enter file name: ")

    data = input("Enter content: ")

    file = open(filename, "w")
    file.write(data)
    file.close()

    print("Data written successfully.")

#-----------------------------------------------------------------------------------------

def read_file():

    filename = input("Enter file name: ")

    try:
        file = open(filename, "r")
        print(file.read())
        file.close()

    except FileNotFoundError:
        print("File not found.")

#-----------------------------------------------------------------------------------------

def append_file():

    filename = input("Enter file name: ")

    data = input("Enter content to append: ")

    file = open(filename, "a")

    file.write(data)
    file.close()
    
    print("Data appended successfully.")

#-----------------------------------------------------------------------------------------

def file_menu():
    while True:
        print("\n********** File Operations **********")
        print("1.Create a new file")
        print("2.Write to a file")
        print("3.Read from a file")
        print("4.Append to a file")
        print("5.Back to main menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_file()

        elif choice == "2":
            write_file()

        elif choice == "3":
            read_file()

        elif choice == "4":
            append_file()

        elif choice == "5":
            break

        else:
            print("Invalid choice.")
