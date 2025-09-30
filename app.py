# # LOOPS
# # for loop

# # fruits = ["apple", "banana", "cherry", "mango", "orange"]
# # for fruit in fruits:
# #    if fruit == "banana":
# #       print("banana is present")
# # else:
# #   print("banana is not present")

# # while loop

# # sort
# # first_array = [1, 2, 3, 4, 5,]
# # second_array = [6, 7, 8, 9, 10]
# # sorted_array = sorted(first_array + second_array)
# # print(sorted_array)

# # set in python

# # a = {1, 2, 2, 4, 5}
# # b = {7, 3, 5, 1, 17, 15}
# # print("a union b:", a | b)
# # print("a intersection b:", a & b)
# # print("a difference b:", a - b)
# # print("b difference a:", a - b)

# # # dictionaries
# # person = {
# #     "name": "test name",
# #     "hobbies": ["reading", "coding", "gaming"],
# #     "age": 20,
# #     "gender": "male",
# #     "interests": n["sci-fi", "technology", "gaming"],

# # }
# # for key in person:
# #     value = person[key]
# #     print(f)
# # print("Hello " + input("What is your name?"))
# # name = "Jack"
# # print(name)

# # # name = "Angela"
# # print("Angela")

# # username = input("What is your name?")
# # length = len(username)

# # # Large Integers
# # print(123_456_789)

# # # Integer = Whole number
# # print(123 + 456)

# # # Float = Floating Point Number
# # print(33.14159)

# # # Boolean
# # # subscripting
# # print("Hello"[0])

# # # PEMDAS ORDER OF PRIORITY LEFT TO RIGHT
# # # PARENTHESIS()
# # # EXPONENT **
# # # MULTIPLICATION *
# # # DIVISION /
# # # ADDITION +
# # # SUBTRACTION -

# # FUNTIONS

# # def greeting(first_name, last_name):
# #     print('Hello', first_name, last_name)
# #     print(f"Welcome back, {first_name} {last_name}")


# # greeting('Oseichukwu', 'MiaMia')

# def user_grade(grade1, grade2):
#     return (grade1 + grade2) / 2


# oseichukwu = user_grade(10, 100)
# if oseichukwu > 60:
#     print('Pass')
# elif oseichukwu > 50:
#     print('Just dey go')
# else:
#     print('Repeat')


# def user_grade2(grade1, grade2):
#     result = (grade1 + grade2) / 2
#     if result > 60:
#         print("Pass")
#     elif result > 50:
#         print("Waka pass")
#     else:
#         print("Repeat class")


# user_grade2(25, 100)


# .........LIST COMPREHENSIO
# numbers = [1, 2, 3, 4, 5,]
# for number in numbers:
#     print(number + (number * 0.25))

# salaries = [200000, 100000, 300000]
# increment = []

# for salary in salaries:
#     new_salary = salary + (salary * 0.25)
#     increment.append(new_salary)

# print(increment)

# List Comprehension
# increment2 = [for salary in salaries]
# Approach using list comprehension
# values = [10, 20, 30]
# new_values = [value * 2 for value in values]
# print(new_values)

# MANUAL

# values = [10, 20, 30]
# new_values = []

# for value in values:
#     result = value * 2
#     new_values.append(result)

# print(new_values)

# BUILT-IN MODULES AND LIBRARIES
# import math
# print(math.sqrt(81))
# import random
# print(random.randint(1, 10))

# datetime (date and time)
# import datetime
# datetime.datetime.now()

from datetime import datetime
print(datetime.now())
