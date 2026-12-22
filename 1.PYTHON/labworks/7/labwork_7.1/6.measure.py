import time

def my_function():
    for i in range(1000000):
        pass

start = time.time()

my_function()

end = time.time()

print("Execution Time:", end - start, "seconds")