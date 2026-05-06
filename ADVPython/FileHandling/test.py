file = open("FileHandling/demo.txt", "r")
print(file) # Object
print(file.read())
file.close()

with open("FileHandling/demo.txt", "r") as f:
    l1 = f.readline()
    l2 = f.readline()
    print(l1)
    print(l2)

with open("FileHandling/demo.txt", "r") as f:
    l3 = f.readlines() # list
    print(l3)

print("--------------------------------")

with open("FileHandling/demo1.txt", "w") as file:
    file.write("My name is Sanju")


with open("FileHandling/demo1.txt", "w") as file:
    file.write("My name is Mani")


with open("FileHandling/demo1.txt", "a") as file:
    file.write("\nMy name is Sanju")


print("--------------------------------")    

with open("FileHandling/demo1.txt", "r+") as file:
    print("Before writing: ", file.read())
    file.seek(7)
    file.write("\nHello Python")