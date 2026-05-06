# MutliLine String needs to be inside """ """
multiLine =  """ Hello, 
 How are you? 
 Thank you!"""
print(multiLine)

s = "I'am Sanju"
print(s)

s = "I'm Sanju and I am from \"Alleppy\""
print(s)

s = "Hello"
s = s + "World"
print(s)

print("-----------------------------------------------------")
#id printing
s1 = "Hello"
s2 = s1 + "World"
print(s1, id(s1))
print(s1, id(s2))

s1 = "Python"
s2 = "python"
print(s1 is s2)

print("-----------------------------------------------------")
a = [1, 2, 3] #List - seperate memory location
b = a
c = [1, 2, 3]
#is => address
#== => content
print(a is b) #true
print(a is c) #false
print(a == c) #true

print("-----------------------------------------------------")
s1 = "True" #String
res = bool(s1)
print(res)
print(type(res))

print("-----------------------------------------------------")
#To upper case
name = "Sanju"
name_updated = name.upper()
print(name_updated)

print("-----------------------------------------------------")
#To remove the spaces
name = "              Sanju"
space_remove = name.strip()
print(space_remove)

print("-----------------------------------------------------")

print("STRING SLICING")

text = "KODNEST"
print()

# POSITIVE INDEX SLICING
print("Q1:", text[0:4])    
print("Q2:", text[1:5])    
print("Q3:", text[2:7])    
print("Q4:", text[3:6])    
print("Q5:", text[4:7])    
print()

# NEGATIVE INDEX SLICING
print("Q6:", text[-4:-1])  
print("Q7:", text[-7:-3])  
print("Q8:", text[-5:-2])  
print("Q9:", text[-6:-4])  
print("Q10:", text[-3:-1]) 
print()

# MIXED POSITIVE & NEGATIVE
print("Q11:", text[1:-1])  
print("Q12:", text[2:-2])  
print("Q13:", text[0:-3])  
print("Q14:", text[-5:6])  
print("Q15:", text[-4:7])  
print()

# EDGE CASES
print("Q16:", text[2:2])   
print("Q17:", text[5:3])   
print("Q18:", text[10:15]) 
print("Q19:", text[-10:3]) 
print("Q20:", text[-2:5])  
print()

print(text[0:4])
print(text[2:7])
print(text[:5])
print(text[3:])
print(text[-4:])
print()

print(text[0:7:2])
print(text[1:6:2])
print(text[::3])
print(text[2:7:3])
print(text[5:7:1])
print()

print(text[6:0:-1])
print(text[::-1])
print(text[5:1:-2])
print(text[4:0:-1])
print(text[-1:-6:-1])
print()

print(text[3:6:-1])
print(text[1:5:-1])
print(text[-2:0:-2])
print(text[0:7:-1])
print(text[3::-1])
print()

print("---------------------------------------------")
# Inbuilt String Methods – Single Program


s = "  kodNest Technologies 123  "


print("Original String:", s) #  kodNest Technologies 123  


# Case conversion methods
print("upper():", s.upper()) # KODNEST TECNOLOGIES 123
print("lower():", s.lower()) #   kodnest technologies 123  
print("capitalize():", s.capitalize()) #  kodnest technologies 123  
print("title():", s.title()) #  kodnest Technologies 123  
print("swapcase():", s.swapcase()) #kODNEST tECHNOLOGIES 123


# Searching & counting
print("find('Tech'):", s.find("Tech")) # 10
print("count('o'):", s.count("o")) #3


# Replace
print("replace('123', '2025'):", s.replace("123", "2025"))
#  kodNest Technologies 2025  


# Start & End check
print("startswith('  kod'):", s.startswith("  kod")) #True
print("endswith('123  '):", s.endswith("123  ")) #True


# Split & Join
words = s.split() #["kodnest","Technologies,"123]
print("split():", words)
print("join():", "-".join(words)) #  kodNest - Technologies - 123  


# Strip spaces
print("strip():", s.strip()) #kodNest Technologies 123
print("lstrip():", s.lstrip())#kodNest Technologies 123  
print("rstrip():", s.rstrip())#  kodNest Technologies 123


# Checking methods
print("isalpha():", s.isalpha())#false
print("isdigit():", s.isdigit())#false
print("isalnum():", s.isalnum())#true


# Length
print("Length of string:", len(s)) #28