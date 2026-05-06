class Employee:
    def __init__(self, name, role, age, salary):
           self.name = name;
           self.role = role;
           self.age = age;
           self.salary = salary;

    def project(self):
          print(f"{self.name} does a project")

    def work(self):
          print(f"{self.name} is working at the moment")

e1 = Employee("Sanju", "Data Analyst", 23, 90000)
e2 = Employee("Rohan", "Frontend-developer", 22, 88000)
e3 = Employee("Amy", "Backend-developer", 23, 80000)

e1.project();
e1.work();
print()

e2.project();
e2.work();
print()

e3.project();
e3.work();
        