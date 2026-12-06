class Vehicle:
    def start(self):
        print("Vehicle is starting")

class Bike(Vehicle):
    def start(self):
        print("Bike starts with a kick")

class Car(Vehicle):
    def start(self):
        print("Car starts with a key")

b = Bike()
c = Car()

b.start()
c.start()