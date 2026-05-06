# Public members -
# Protected _ -

class Person:
    def __init__(self, name):
        self._name = name # Protected

class Student(Person):
    def display(self):
        print(self._name)            

p = Person("Ramu")
print(p._name) 

s = Student("Mohan")
s.display()
print(s._name)

# Private Memebers

class Employee:
    def __init__(self, salary):
        self.__salary = salary # Private

    def getSalary(self):
        return self.__salary

    def setSalary(self, amount):
        if amount >= 0:
            self.__salary = amount


e = Employee(10000)
print(e.getSalary())
e.setSalary(50000) 
print(e.getSalary())    

# Name Mangling _classname__varibale name
print(e._Employee__salary)

