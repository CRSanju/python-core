# Adding two numbers
def add():
    a = 10
    b = 20
    print(a + b)
add()   
print("-----------------------------------------------------")

#Square of a number
def square():
    a = int(input("Enter a number "))
    print(a * a)
square()    
print("-----------------------------------------------------")

# Largest of the three
def largest():
    a = int(input("Enter the first number "))
    b = int(input("Enter the second number "))
    c = int(input("Enter the third number "))
    if a > b and a > c:
        print(a, "is the largest number")
    elif b > a and b > c:
        print(b, "is the largest number")
    else:
        print(c, "is the largest number")
largest()
