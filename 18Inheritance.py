class Employee:
    def __init__(self, name, age, salary, role):
        self.name = name
        self.age = age
        self.salary = salary
        self.role = role

    def displayInfo(self):
        print(
            f"Name: {self.name}, Age: {self.age}, Salary: {self.salary}, Role: {self.role}"
        )

    def work(self):
        print(f"{self.name} is working as a {self.role}.")    


class Developer(Employee):

    def work(self):
        print(f"{self.name} is writing code.")

    def project(self, projectName):
        print(f"{self.name} is debugging the code.")


class Tester(Employee):

    def work(self):
        print(f"{self.name} is testing the code.")

    def project(self, projectName):
        print(f"{self.name} is testing the project: {projectName}")


dev = Developer("Alice", 30, 80000, "Developer")
tester = Tester("Bob", 28, 60000, "Tester")

dev.displayInfo()
dev.work()
dev.project("Project A")

tester.displayInfo()
tester.work()
tester.project("Project A")

