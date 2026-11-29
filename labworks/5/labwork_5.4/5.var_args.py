class Calculator:
    def multiply(self, a, b=1, c=1):
        return a * b * c

calc = Calculator()

print("Two numbers:", calc.multiply(5, 4))
print("Three numbers:", calc.multiply(5, 4, 3))
print("One number:", calc.multiply(7))