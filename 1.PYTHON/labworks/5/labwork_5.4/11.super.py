class Employee:
    def __init__(self):
        print("Employee constructor called")

class Manager(Employee):
    def __init__(self):
        super().__init__()
        print("Manager constructor called")

obj = Manager()