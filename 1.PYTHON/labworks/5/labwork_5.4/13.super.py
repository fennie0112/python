class Base:
    def display(self):
        print("This is Base class")

class Derived(Base):
    def display(self):
        super().display()
        print("This is Derived class")

obj = Derived()
obj.display()