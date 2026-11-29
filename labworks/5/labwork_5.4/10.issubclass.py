class Person:
    pass

class Student(Person):
    pass

print("Is Student a subclass of Person?", issubclass(Student, Person))
print("Is Person a subclass of Student?", issubclass(Person, Student))