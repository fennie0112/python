import datetime
import time

#-----------------------------------------------------------------------------------------

def display_current_datetime():

    print("Current Date and Time:", datetime.datetime.now())

#-----------------------------------------------------------------------------------------    

def date_time_difference():

    date1 = input("Enter first date (YYYY-MM-DD): ")
    date2 = input("Enter second date (YYYY-MM-DD): ")

    d1 = datetime.datetime.strptime(date1, "%Y-%m-%d")
    d2 = datetime.datetime.strptime(date2, "%Y-%m-%d")

    print("Difference:", abs(d2 - d1))


#-----------------------------------------------------------------------------------------    

def custom_date_format():

    now = datetime.datetime.now()

    print("1.", now.strftime("%d-%m-%Y"))
    print("2.", now.strftime("%B %d, %Y"))
    print("3.", now.strftime("%A, %d %B %Y"))

#-----------------------------------------------------------------------------------------    

def stopwatch():

    input("Press Enter to start stopwatch...")
    start = time.time()

    input("Press Enter to stop stopwatch...")
    end = time.time()

    print("Time taken:", round(end - start, 2), "seconds")

#-----------------------------------------------------------------------------------------

def countdown_timer():

    seconds = int(input("Enter countdown time in seconds: "))

    for i in range(seconds, 0, -1):
        print(i)
        time.sleep(1)
    
    print("Time's up!")

#-----------------------------------------------------------------------------------------

def datetime_menu():
    while True:
        print("\n********** DateTime and Time operations **********")
        print("1.Display Current Date and Time")
        print("2.Calculates the difference between two dates/times")
        print("3.Format date into custom formats")
        print("4.stopwatch")
        print("5.countdown timer")
        print("6.Back to main menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_current_datetime()
        elif choice == "2":
            date_time_difference()
        elif choice == "3":
            custom_date_format()
        elif choice == "4":
            stopwatch()
        elif choice == "5":
            countdown_timer()
        elif choice == "6":
            break
        else:
            print("Invalid choice.")
