class Grandparent:
    pass

class Parent(Grandparent):
    pass

class Child(Parent):
    pass

print("Is Child subclass of Parent?", issubclass(Child, Parent))
print("Is Child subclass of Grandparent?", issubclass(Child, Grandparent))
print("Is Parent subclass of Grandparent?", issubclass(Parent, Grandparent))