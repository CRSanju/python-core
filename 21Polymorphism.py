print("------Method Overriding(Runtime polymorphism)---------")


class Parent:
    def marry(self):
        print("Marry at the age of 28-30")


class Child(Parent):
    def marry(self):
        print("Marry at the age of 30")


c = Child()
c.marry()

print("-----------Method Overloading(Compile time)-------------")


class Test:
    def add(self, a, b):
        return a + b

    def add(self, a, b, c):
        return a + b + c


t = Test()
# print(t.add(2, 4)) //Error
print(t.add(3, 3, 3))


# Using *args(0...n) (Flexible arguments, Functional arguments)
class Math:
    def add(self, *numbers):
        return sum(numbers)


m = Math()
print(m.add(2, 4))
print(m.add(2, 4, 6, 8))

# Number allows any number of arguments

print("---------------Operator Overloading---------------")


class Student:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value


n1 = Student(10)
n2 = Student(20)

print(n1 + n2)


class Number:
    def __init__(self, value):
         self.value = value

    # Operator overloading for +
    def __add__(self, other):
        print(f"Adding {self.value} + {other.value}")  # ((5+ 10) + 15)
        return Number(self.value + other.value)

    def __str__(self):
        return str(self.value)


a = Number(5)
b = Number(10)
c = Number(15)
d = Number(20)

# Using more than 2 objects
result = a + b + c + d

print("Final Result:", result)

print("----------------Duck Typing----------------")


class Parrot:
    def fly(self):
        print("Parrot is flying high")


class Airoplane:
    def fly(self):
        print("Airoplane is taking off!")


def makeFly(value):
    value.fly()


p = Parrot()
a = Airoplane()

makeFly(p)
makeFly(a)
