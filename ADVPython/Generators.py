def genFunc():
    yield 1
    yield 2
    yield 3


try:
    gen = genFunc()
    print(next(gen)) # 1
    print(next(gen)) # 2
    print(next(gen)) # 3
    print(next(gen)) # ?
except:
    print("No more values present")    


print("-------------------------------------------")

# Normal function
def normal():
    return [2, 3, 4]

print(normal())    


