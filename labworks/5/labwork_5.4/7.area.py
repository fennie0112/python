class Circle:
    @staticmethod
    def area(r):
        print("Area of Circle:", 3.14 * r * r)

class Rectangle:
    @staticmethod
    def area(l, b):
        print("Area of Rectangle:", l * b)

Circle.area(5)
Rectangle.area(10, 5)