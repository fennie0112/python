class Vehicle:
    def start(self):
        print("Vehicle is starting...")

class Bike(Vehicle):
    def start(self):
        print("Bike is starting with kick...")

class Car(Vehicle):
    def start(self):
        print("Car is starting with key...")

b = Bike()
c = Car()

b.start()
c.start()