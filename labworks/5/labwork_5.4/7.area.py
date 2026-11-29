class AreaCalculator:
    @staticmethod
    def area(r):          # for circle
        return 3.14 * r * r

    @classmethod
    def area_rect(cls, l, w):   # for rectangle
        return l * w

print("Area of Circle:", AreaCalculator.area(5))
print("Area of Rectangle:", AreaCalculator.area_rect(4, 6))