name = "Sanju"# String
name = 3 # integer
print(name)

# a = "Sanju"
# b = "Sanju"
# c = "Sanju"

a = b = c = "Sanju"
print(a, b, c)

a, b, c = 10, 20, 30
print(a, b, c)

p = 4 #Integer
P = "Sanju" #String

print(p)
print(P)


#26 - 02


#Area of rectangle
length = 10
width = 20
area = length * width
print("Area of the rectangle is " +  str(area)) # str + str(int)

# The area of the rectangle is 200 where len is 10 and width is 20 !
print("The area of rectangle", area, "where len is", length, "and width", width, "!")

#String formatting
print(f"The area of rectangle {area} where len is {length} and width {width} !")