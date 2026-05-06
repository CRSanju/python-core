# List - Collection of multiple values stored in a single variable - heterogenous
# Ordered, mutable, allow duplications

numbers = [10, 20, 30, 40]
print(numbers)

data = [10, 34.5, "Sanju", True]
print(data)

# Index always starts from 0
print(data[2])

data[2] = "Chandhu"
print(data)

# Adding Elements 
numbers = [10, 20, 30, 40]
print(numbers)
numbers.append(60) # Add element to the end
print(numbers)
numbers.insert(1, 70) # Add element in the middle
print(numbers)


# Remove elements
numbers.remove(70) # value
print(numbers)
numbers.pop(4) # index
print(numbers)

print(len(numbers)) # 4

# Printing using for loop 
numbers.append(100)
for i in numbers:
    print(i, end=" ")
print()

# extend()
list1 = [1, 2, 3]
list2 = [4, 5 ,6]
newList = list1 + list2
print(newList)
list1.extend(list2)
print(list1) # [1, 2, 3, 4, 5, 6]

list3 = [4, 3, 1, 9]
print(list3)
list3.sort() # ascending order
print(list3)
list3.reverse() #descending order
print(list3)

words = input().split()
print(words)

fruits = ["apple", "mango", "banana", "banana"]
print(fruits.index("banana")) # 2
print(fruits.count("banana")) # 2

fruitsList = fruits.copy()
print(fruitsList)

del fruitsList
print(fruitsList)