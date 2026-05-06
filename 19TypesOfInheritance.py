# Single Inheritance
# One Child class inherting from Parent class
class Vehicle:
    def start(self):
        print("Vehicle starts")

class Car(Vehicle):
    pass

c = Car()
c.start()

print("--------------------------------------------------------")


# Multiple Inheritance - MRO
# One child inherits from multiple parents.
class Engine:
    def engineType(self):
        print("Petrol Engine")

class Wheels:
    def wheelCount(self):
        print("4 Wheels")


class Car(Engine, Wheels):
    pass

c = Car()
c.engineType()
c.wheelCount()

print("-------------------------------------------------------")

# Multilevel Inheritance
# Base Class
class Vehicle:
    def start(self):
        print("The vehicle is starting.")

# Intermediate Class
class Car(Vehicle):
    def honk(self):
        print("The car is honking. Beep beep!")

# Subclass
class ElectricCar(Car):
    def charge(self):
        print("The electric car is charging.")

# Creating Instance
electric_car = ElectricCar()
electric_car.start()
electric_car.honk()
electric_car.charge()


print("-------------------------------------------------------")

# Hirarchecal Inheritance
# Base Class
class Appliance:
    def plug_in(self):
        print("The appliance is plugged in.")


# Subclass 1
class WashingMachine(Appliance):
    def wash_clothes(self):
        print("The washing machine is washing clothes.")


# Subclass 2
class Refrigerator(Appliance):
    def cool_food(self):
        print("The refrigerator is cooling food.")


washer = WashingMachine()
fridge = Refrigerator()

washer.wash_clothes()
fridge.plug_in()
fridge.cool_food()
washer.plug_in()


print("-------------------------------------------------------")


# Hybrid Inheritance
# Base Class
class Vehicle:
    def start(self):
        print("The vehicle is starting.")

# Subclass 1
class Car(Vehicle):
    def honk(self):
        print("The car is honking. Beep beep!")

# Subclass 2
class Electric:
    def charge(self):
        print("The vehicle is charging.")

# Subclass 3 inheriting from Car and Electric (Hybrid Inheritance)
class ElectricCar(Car, Electric):
    def drive(self):
        print("The electric car is driving silently.")

# Creating Instance
electric_car = ElectricCar()
electric_car.start()
electric_car.charge()
electric_car.drive()
