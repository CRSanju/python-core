#if
age = 23
if age >= 18:
    print("Eligible")
print("--------------------------------------")

#if-else
age = 13
if age >= 18:
    print("Eligible")
else:
    print("Not Eligible")
print("--------------------------------------")

#elif
marks = 87
if marks >= 90:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 40:
    print("Pass")
else:
    print("Fail")

print("--------------------------------------")
#Nested-if
grade = 92
if grade >= 40:
    if grade >= 90:
        print("You got a high score")
    else:
        print("Pass")
else:
    print("Fail")        
print("--------------------------------------")
    
 #match
 
day = 3
match day:
    case 1: print("Monday")
    case 2: print("Tuesday")
    case 3: print("Wednesday")
    case 4: print("Thursday")
    case _: print("Invalid Day")

print("--------------------------------------")    

# 3, 4, 5 - summer 6, 7, 8 - rainy 9, 10, 11, 12 - winter

month = 4
match month:
    case 3 | 4 | 5: print("Summer")
    case 6 | 7 | 8: print("Rainy")
    case 9 | 10 | 11 | 12: print("Winter")
    case _: print("Invalid Season")

print("That is it with conditional statements")
print("++++++++++++++++++++++++++++++++++++++++++++++++")

