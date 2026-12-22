import time

start = 0
total = 0
running = False

while True:
    print("\n1. Start")
    print("2. Stop")
    print("3. Reset")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        if running == False:
            start = time.time()
            running = True
            print("Stopwatch Started")

    elif choice == 2:
        if running == True:
            total = total + (time.time() - start)
            running = False
            print("Stopwatch Stopped")
            print("Time:", total, "seconds")

    elif choice == 3:
        start = 0
        total = 0
        running = False
        print("Stopwatch Reset")

    elif choice == 4:
        break

    else:
        print("Invalid Choice")