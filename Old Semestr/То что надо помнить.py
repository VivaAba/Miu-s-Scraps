                        # Это Задания с Лоопами/Циклами

# 1 задание

# c = 0
# b = 0
# for i in range(56):
#     if i % 2 == 0:
#         c += 1
#     else:
#         b += 1
# print(f'Even Numbers: {c}, Odd Numbers: {b}')

# 2 Задание

# for i in range (1,11):
#     print(f'1 * {i} = {i}')

# 3 Задание

# for i in range (1,11):
#     for b in range (1,11):
#         print(f'{i} * {b} = {i * b}')
#     print()

# 4 Задание

# for i in range(101):
#     if i % 3 == 0 and i % 5 == 0:
#         print('FizzBuzz')
#     elif i % 3 == 0:
#         print('Fizz')
#     elif i % 5 == 0:
#         print('Buzz')
#     else:
#         print(i)

# 5 Задание

# Scores = []
# a = int(input('How Many Students in your class?\n\tAmount: '))
# for i in range(1, a + 1):
#     b = int(input(f'{i} Student score: '))
#     Scores.extend([b])
# print(f'Results:\n The Best Score is: {max(Scores)}, The Average is: {sum(Scores)/a}, The Worst is: {min(Scores)}')




                            # Задания с Функциями


# 1 Задание

# def Twil(a,b):
#     return a * b
# c = Twil(5, 121)
# print(c)

# 2 Задание

# def Rain(a):
#     if a % 2 == 0:
#         return 'Even'
#     else:
#         return 'Odd'
# c = Rain(6)
# print(c)

# 3 Задание
 
# def Rari(a,b,c):
#     if a >= b and a >= c:
#         return a
#     elif c >= a and c >= b:
#         return c
#     else:
#         return b
# s = Rari(60,112, 231)
# print(s)

# 4 Задание

# Disc = []
# def Flut(Disc):
#     return sum(Disc)
# print(Flut([4,2,4,6]))

# 5 Задание

# Write a Python function show_employee()that 
# takes <name> and <salary> as a parameter and displays it when called.
# Default salary should be 1_000_000 if not provided as a parameter. 

# Expected Result: show_employee("Bob", 1_500_000) => Name: Bob, Salary: 1500000
# Expected Result: show_employee("Dave") => Name: Dave, Salary: 1000000


# def show_employee(name, salary = 1000000):
#     return (f'Name: {name}, Salary: {salary}')
# print(show_employee('Bob', 1500000))
# print(show_employee('Dave'))


                            # While Loops

# 1 Задание

# b = ''
# b = int(input('Enter Start: '))
# while b != 0:
#     print(b)
#     b -= 1


# 2 Задание

# Apple = []

# b = ''
# while  b != 0:
#     b = int(input('Enter Number: '))
#     Apple.append(b)
# print(sum(Apple))

# 3 Задание

# password = ''

# while password != 'programming1':
#     password = input('Enter Password: ')
#     print('Wrong. Try Againg')
# print('Access granted!')

# 4 Задание:

# Number = 0
# a = int(input('Enter Any number: '))
# while Number != 10:
#     Number += 1
#     print(f'{a} * {Number} = {a * Number}')

# 5 Задание

Scores = []
a = int(input('Amount of Home Works: '))
for i in range(1,a+1):
    b = int(input(f'Scores of {i}: '))
    print()
    Scores.extend([b])
print(sum(Scores)/a)