t = (1, 2, 6, 7, 8)
print(t)
print(t[1:4])  # 3 6 7
print(t[:3])  # 1 2 6

#      -4     -3    -2   -1
# index 0      1     2    3
t1 = ("Sanju", 5.6, 100, "A")
print(t1)
print(t1[0])  # Sanju
print(t1[-4])

# #Immutable
# t1[0] = "Chandhu" # There will be an error as it is not mutable

t2 = (3, 0) * 3
print("t2",type(t2))
print("t2",t2)

# operations
tup = (1, 2, 3, 4)
print(len(tup))
# Concatenation
print(t1 + tup)

def name():
    n1 = "Sanju"
    n2 = "Sanjana"
    n3 = "Sai"
    return (n1, n2, n3)

print(name())

# packing and unpacking
student = ("Ravi", 20, "Physics")
print(student)

name, age, course = student
print(name)
print(age)
print(course)
