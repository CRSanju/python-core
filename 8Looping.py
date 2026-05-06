# loopig statements for / while

# 0 1 2 3 4
for i in range(5):
    print(i)

print("---------------------------------------------")
i = 0
while i <= 4:
    print(i)
    i += 1


print("---------------------------------------------")
# even number - 2 4 6 8 10
for i in range(1, 11):
    if(i % 2 == 0):
        print(i)

print("---------------------------------------------")
num = 1
while(num <= 10):
    if(num % 2 == 0):
        print(num)
num += 1        