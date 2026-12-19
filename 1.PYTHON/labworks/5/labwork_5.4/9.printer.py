class Printer:
    def print(self, *args):
        for i in args:
            print(i)

obj = Printer()

obj.print("Hello Fennie")
obj.print(100)
obj.print("Python", 200)