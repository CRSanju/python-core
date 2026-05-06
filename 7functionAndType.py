# No Arguments and no return value
def add():
    a = 10
    b = 20
    print(a + b)
add()   
print("-----------------------------------------------------")

# No arguments but return value
def add():
    a = 10
    b = 34
    return (a + b)
result = add()
print(result)
print("-----------------------------------------------------")

# Arguments but no return value
def add(a, b):
    print(a + b)
add(100, 200)  
print("-----------------------------------------------------")

# With argument and return value
def add(a, b):
    return (a + b)
print(add(500, 400))
print("-----------------------------------------------------")

# Write function to find the cube of a number
def cube():
    a = 10
    print(a * a * a)
cube()

def cube():
    a = 11
    return (a * a * a)
print(cube())

def cube(a):
    print(a * a *a)
cube(12)

def cube(a):
    return (a * a* a)
print(cube(13))

