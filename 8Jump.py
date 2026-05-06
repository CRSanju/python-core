# Break

# Break when the num is 3

for i in range(1, 6):
    if i == 3:
        break
    print(i)
    
print("----------------------------------------------")    
# Continue when num is 3    
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

print("----------------------------------------------") 
# Return
def sqaure(n):
    return n * n
print(sqaure(5))

print("----------------------------------------------") 
# Pass
for i in range(0, 5):
    pass

def add():
    pass
add()