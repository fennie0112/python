import math

def calculate_factorial():

    num = int(input("Enter a number: "))

    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    print("Factorial =", fact)
        
#----------------------------------------------------------------------------

def compound_interest():
   
   p = int(input("Enter Principal Amount: "))
   r = int(input("Enter Rate of Interest: "))
   t = int(input("Enter Time in years: "))
   
   amount = p * (1 + r / 100) ** t
   
   ci = amount - p
   
   print("Compound Interest =", round(ci, 2))

#------------------------------------------------------------------------------

def trigonometric_calculations():

    angle = float(input("Enter angle in degrees: "))
    radians = math.radians(angle)

    print("Sine =", round(math.sin(radians), 4))
    print("Cosine =", round(math.cos(radians), 4))
    print("Tangent =", round(math.tan(radians), 4))

#----------------------------------------------------------------------------------    

def area_of_geometric_shapes():
    while True:
        print("\n1.Circle")
        print("2.Rectangle")
        print("3.Triangle")
        print("4.Square")
        print("5.Back to menu")
        choice = input("Choose a shape: ")


        if choice == "1":

            radius = float(input("Enter radius: "))

            print("Area of Circle =", math.pi * radius * radius)


        elif choice == "2":

            length = float(input("Enter length: "))
            width = float(input("Enter width: "))

            print("Area of Rectangle =", length * width)


        elif choice == "3":

            base = float(input("Enter base: "))
            height = float(input("Enter height: "))

            print("Area of Triangle =", 0.5 * base * height)


        elif choice == "4":

            side = float(input("Enter side: "))

            print("Area of Square =", side * side)


        elif choice == "5":
            break

        else:
            print("Invalid choice.")

#-------------------------------------------------------------------------------------

def mathematical_menu():
    while True:
        print("\n********** Mathematical Operations **********")
        print("1.Calculate Factorial")
        print("2.Solve Compound Interest")
        print("3.Trigonometric Calculations")
        print("4.Area of Geometric Shapes")
        print("5.Back to main menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            calculate_factorial()

        elif choice == "2":
            compound_interest()

        elif choice == "3":
            trigonometric_calculations()

        elif choice == "4":
            area_of_geometric_shapes()

        elif choice == "5":
            break

        else:
            print("Invalid choice.")
