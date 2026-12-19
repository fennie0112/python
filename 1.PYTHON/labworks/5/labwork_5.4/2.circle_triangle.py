class Shape:
    def area(self):
        print("Area of Shape")

class Circle(Shape):
    def area(self):
        r = 5
        print("Area of Circle:", 3.14 * r * r)

class Rectangle(Shape):
    def area(self):
        l = 10
        b = 5
        print("Area of Rectangle:", l * b)

c = Circle()
r = Rectangle()

c.area()
r.area()