

sales = [150,250,320,110,250]
filter_Data = list(filter(lambda x:x > 200,sales))
print(filter_Data)

sales= [150,250,320,110,250]
total = reduce(lambda x,y: x+y,sales)
print(total)

def fun(a,b)
    if a>b:
        return a

    else:
        return b

max_val = reduce(lambda x,y)