class Transport:
    def travel(self):
        print("Transport is travelling")

class Train(Transport):
    def travel(self):
        print("Train travels on railway tracks")

class Plane(Transport):
    def travel(self):
        print("Plane travels in the sky")

t = Train()
p = Plane()

t.travel()
p.travel()