
class Vehicle:
    def __init__(self, brand, name):
        self.brand = brand
        self.name = name

    def vehicle_info(self):
        print("Brand:", self.brand)
        print("Name:", self.name)


class Car(Vehicle):
    def __init__(self, brand, name, fuel_type):
        super().__init__(brand, name)
        self.fuel_type = fuel_type

    def car_info(self):
        print("Fuel Type:", self.fuel_type)


class ElectricCar(Car):
    def __init__(self, brand, model, fuel_type, battery_capacity):
        super().__init__(brand, model, fuel_type)
        self.battery_capacity = battery_capacity

    def electric_car_info(self):
        self.vehicle_info()
        self.car_info()
        print("Battery Capacity:", self.battery_capacity)


obj = ElectricCar("Tesla", "Model 3", "Electric", "75 kWh")

obj.electric_car_info()
