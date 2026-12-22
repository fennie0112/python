import uuid

def unique_id_menu():

    while True:
        print("\n********** Generate Unique Identifiers **********")

        print("1.Generate Unique Identifier")
        print("2.Back to main menu")


        choice = input("Enter your choice: ")

        if choice == "1":
            print("Unique Identifier =", uuid.uuid4())

        elif choice == "2":
            break

        else:
            print("Invalid choice.")
