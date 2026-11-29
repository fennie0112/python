class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        print("Employee constructor called")

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)   # calling parent constructor
        self.department = department
        print("Manager constructor called")

m = Manager("Rahul", 50000, "IT")
print("Name:", m.name)
print("Salary:", m.salary)
print("Department:", m.department)