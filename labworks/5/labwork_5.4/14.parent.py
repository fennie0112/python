class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Admin(User):
    def __init__(self, name, age):
        super().__init__(name, age)

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

obj = Admin("Fennie", 18)
obj.display()