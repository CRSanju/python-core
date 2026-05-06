num = [11, 22, 33, 44]

# for i in num:
#     print(i)

try:
    myNum = iter(num) # Will orint Object
    print(next(myNum)) 
    print(next(myNum)) # will print next in the print # 11 22
    print(next(myNum)) 
    print(next(myNum)) 
    print(next(myNum)) 
except:
    print("No more itmes")    


print("--------------------------------------------")

class CountUpTo:
    def __init__(self, limit):
        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < self.limit:
            self.current += 1
            return self.current
        else:
            raise StopIteration

counter = CountUpTo(6)
for number in counter:
    print(number)        

print("--------------------------------------------")