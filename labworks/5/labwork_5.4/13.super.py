class Base:
    def display(self):
        print("This is Base class method")

class Derived(Base):
    def display(self):
        super().display()          # calling parent method
        print("This is Derived class method")

d = Derived()
d.display()