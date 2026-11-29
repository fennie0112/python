class Printer:
    def print_data(self, data1=None, data2=None):
        if data1 is not None and data2 is not None:
            print("String + Integer:", data1, data2)
        elif data1 is not None:
            if isinstance(data1, str):
                print("String:", data1)
            else:
                print("Integer:", data1)
        else:
            print("Nothing to print")

p = Printer()
p.print_data("Hello")
p.print_data(100)
p.print_data("Age:", 25)