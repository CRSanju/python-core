lst = [1, 2, 3, 4, 5]
updatedlst = []


def multi():
    for i in lst:
        updatedlst.append(i * 2)


multi()
print(updatedlst)

print("---------------------------------------------------")

evenUpdated = []


def even():
    for i in lst:
        if i % 2 == 0:
            evenUpdated.append(i)


even()
print(evenUpdated)

print("---------------------------------------------------")


def totalSum():
    sum = 0
    for i in lst:
        sum = sum + i
    return sum


print(totalSum())

print("---------------------------------------------------")
# Map

def multi(x):
    return x * 2

multiUpdated = list(map(multi, lst))
print(multiUpdated)

multiUpdate = list(map(lambda x: x * 2, lst))
print(multiUpdate)


print("---------------------------------------------------")
# Filter

def even(x):
    return x % 2 == 0

evenUpdated = list(filter(even, lst))
print(evenUpdated)

evenUpdate = list(filter(lambda x: x % 2 == 0, lst))
print(evenUpdate)

print("---------------------------------------------------")
# Reduce
from functools import reduce

def sum(a, b):
    return a + b

add = reduce(sum, lst)
print(add)

total = reduce(lambda a, b: a + b, lst)
print(total)
