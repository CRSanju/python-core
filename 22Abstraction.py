from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class UPI(Payment):
    def payment(self, amount):
        print(f"Paid {amount} using UPI")

class CreditCard(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using Credit Card")

c = CreditCard()
c.pay(500)

print("--------------Example 2---------------")

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car is starting")

    def stop(self):
        print("Car is stopping")

myCar = Car()
myCar.start() # Output: Car is starting
myCar.stop()  # Output: Car is stopping           
