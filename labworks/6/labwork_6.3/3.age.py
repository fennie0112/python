age = int(input("Enter your age: "))

try:
    assert age > 18, "Age must be above 18."

    print("Age is valid.")

except AssertionError as e:
    print("AssertionError:", e)