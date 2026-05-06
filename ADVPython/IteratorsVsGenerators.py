# def countNum(n):
#     numbers = []
#     count = 1
#     while count <= n:
#         numbers.append(count)
#         count += 1
#     return numbers

# userNum = int(input("Enter the count")) 
# for n in countNum(userNum):
#     print(n)


print("--------------------------")

def countNum(n):
    count = 1
    while count <= n:
        yield count
        count += 1

userNum = int(input("Enter the count"))

for n in countNum(userNum):
    print(n)