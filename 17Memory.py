# Python attributes/varibles and Methods
class Student:

    institute = "kodnest"  # class attributes / class varibale - static varibale in JAVA

    def __init__(self, name, age):
        self.name = name  # Instance attributes
        self.age = age

    # Instance variable & Instance Methods (self) - ref varibale access
    def study(self):
        print(f"{self.name} studies")  # this is also an Instance attributes

    # class method - (cls) - classname, ref
    @classmethod
    def instituteChange(cls, newInstitute):
        cls.institute = newInstitute

    # Static method - classname, ref
    @staticmethod
    def studentTrip():
        print("Student likes to go for trip")


Student.instituteChange("Kodnest pvt limited")  # class varibable calling

s1 = Student("Ram", 22)
print(
    f"{s1.name}, {s1.age}, {Student.institute}"
)  # You can access class varibale with class nam ref varibale
s1.study()
print()
s2 = Student("Amy", 23)
print(f"{s2.name}, {s2.age}, {s2.institute}")
s2.study()

print()

# Calling a static method
s2.studentTrip()
s1.studentTrip()
Student.studentTrip()

print()
print()
