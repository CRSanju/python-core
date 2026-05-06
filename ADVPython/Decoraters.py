# @decorator name

def decor(func):
    def wrapper(name):
        if name == "Sanju":
            print(f"{name}, likes KFC")
        else:
            return func(name)
    return wrapper        

@decor
def process(name):
    print(f"{name}, likes Biriyani")

process("Sanju")
process("Abhi")
process("Aditya")
process("Ashraf")

print("-----------Example-------------------")

# Decorator function
def smartdiv(func):
    def inner(a, b):
        if b == 0:
            print("Divison by 0 is not possible")
        else:
            return func(a, b)
    return inner        


# Original function
@smartdiv
def div(a, b):
    print(a/b)

div(10,2)
div(10,5)
div(10,0)    

