# Code raise Exception

#Example 1
print("Program started")
try:
    a = 10 / 0
except (ZeroDivisionError) as e:
    print("An Error Occured.", e)

print("Thank You")

#Example 2
print("Program started")
try:
    a = 10 / b
except:
    print("An Error Occured.")

print("Thank You")

#Example 3
try:
    num =  int(input("Enter a number"))
    result = 10 / num # Exception Zero, valueError
    print(result);

except ZeroDivisionError:
    print("Error, cannot be divided by zero")

except ValueError:
    print("Error, Integer value should be given")    

#Generic Block
except:
    print("Error is occured")    


# Example 4 - try - except with else, finally block always executes

try:
    num =  int(input("Enter a number"))
    result = 10 / num # Exception Zero, valueError
    print(result);
except ZeroDivisionError:
    print("Error, cannot be divided by zero")
else:
    print("Divison successful", result)
finally:
    print("Program executed")    

print("---------------------15/04/2026---------------------")

a = int(input("Enter the value of a:"))
b = int(input("Enter the value of b:"))
c = [1, 2, 3]

try:
    result = a / b
    print("Result: ", result)
    print("Element: ", c[5] )
except (ZeroDivisionError, ValueError, IndexError, NameError) as e:
    print("Error occurred: ", e)
finally:
    print("Execution  completed!") 

# Example 5 - raise keyword
age = int(input("Enter the age: "))
if age < 0:
    raise ValueError("Age cannot be negative")

print("Your age is:", age)   

def calculate_square_root(number):
    if number < 0:
        raise ValueError("Cannot calculate the square root of a negative number.")
    return number ** 0.5

try:
    result = calculate_square_root(-9)
    print(f"The result is: {result}")
except ValueError as e:
    print(f"Error: {e}")  
    
# Custom Exception
class InvalidMarksError(Exception):
    pass

try:
    marks = int(input("Enter the marks"))

    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks should be between 0 to 100")

    print(f"Marks is : {marks}")
except InvalidMarksError as e:
     print("Custom Error ", e)


# Example
print("Program Started")

try:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username != "admin":
        raise Exception("Invalid Username")
    
    if password != "1234":
        raise Exception("Invalid Password")
    
    print("Login Successful")
except Exception as e:
    print("Login failed: ", e)
finally:
    print("Program ended")        
