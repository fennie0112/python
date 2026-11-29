class Animal:
    def speak(self):
        print("Animal makes a sound")

class Dog(Animal):
    def speak(self):
        print("Dog barks: Woof Woof!")

class Cat(Animal):
    def speak(self):
        print("Cat meows: Meow Meow!")

# Create objects
d = Dog()
c = Cat()

d.speak()
c.speak()