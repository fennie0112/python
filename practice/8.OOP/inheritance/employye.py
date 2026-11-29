class Employee:
    def __init__(self, name, employee_id, basic_salary):
        self.name = name
        self.employee_id = employee_id
        self.basic_salary = basic_salary

    def show_employee(self):
        print("Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Basic Salary:", self.basic_salary)


class Manager(Employee):
    def __init__(self, name, employee_id, basic_salary, department):
        super().__init__(name, employee_id, basic_salary)
        self.department = department

    def show_manager(self):
        self.show_employee()
        print("Department:", self.department)


class SeniorManager(Manager):
    def __init__(self, name, employee_id, basic_salary, department, bonus):
        super().__init__(name, employee_id, basic_salary, department)
        self.bonus = bonus

    def calculate_total_salary(self):
        total = self.basic_salary + self.bonus
        return total


obj = SeniorManager("Fennie", 101, 30000, "IT", 5000)

obj.show_manager()
print("Bonus:", obj.bonus)
print("Total Salary:", obj.calculate_total_salary())