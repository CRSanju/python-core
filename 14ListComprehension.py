# Square of numbers
# Without List Comprehension
sqr = [1, 2, 3, 4, 5]
new_sqr = []
for n in sqr:
    new_sqr.append(n * n)
print(new_sqr)
# With
lcnew_sqr = [n * n for n in sqr]
print(lcnew_sqr)


# 2.Odd numbers only
# Without List Comprehension
odd_num = []
for n in sqr:
    if n % 2 != 0:
        odd_num.append(n)
print(odd_num)
# With
numbers = [1, 2, 3, 4, 5, 6, 7]
lcodd_new = [num for num in numbers if num % 2 != 0]
print(lcodd_new)

# 3.Convert String to upperCase
# Without List Comprehension
fruits = ["apple", "banana", "mango", "watermelon"]
upper_fruits = []
for i in fruits:
    upper_fruits.append(i.upper())
print(upper_fruits)
# With
lcfruits_new = [fruit.upper() for fruit in fruits]
print(lcfruits_new)

# 4.Numbers greater than 10
# Without List Comprehension
num = [1, 33, 6, 21, 65, 93]
new_num = []
for i in num:
    if i > 10:
        new_num.append(i)
print(new_num)
# With
lcnew_num = [n for n in num if n > 10]
print(lcnew_num)


# 5. Change all negactive numbers to 0
# Without List Comprehension
n = [10, -20, 30, -40, 50]
new_n = []
for i in n:
    if i < 0:
        new_n.append(0)
    else:
        new_n.append(i)
print(new_n)
# With
lcnew_n = [0 if i < 0 else i for i in n]
print(lcnew_n)

# 6. Length of each word
# Without List Comprehension
cars = ["bmw", "nissan", "maruti", "toyota"]
cars_len = []
for i in cars:
    cars_len.append(len(i))
print(cars_len)
# With
lccars_len = [len(c) for c in cars]
print(lccars_len)
