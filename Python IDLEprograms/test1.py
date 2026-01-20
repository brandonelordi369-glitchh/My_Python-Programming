# dict1 = {
#    # id => employee
#     0o01 : "Imdad",
#     0o02 : "Zaki",
#     0o03 : "Clarke",
#     0o12 : "Sachin"
# }
# print(dict1)
# # Octal integer 0o01 etc., search about it.
# from curses.ascii import islower


# def prime():
#     n = int(input("Enter a number to check: "))
#     if n % 2 == 0:
#         print("Number is not prime \n")
#     else:
#         print("Number is prime \n")

# prime()


# def func(x, y=100):
#     tmp = x + y
#     x+= tmp
#     if y!=200:
#         print(tmp, x, x)
# a = 20
# b = 10
# func(b)
# print(a, b)
# func(a, b)
# print(a, b)


# def lenWords(STRING):
#     t1 = []
#     f = STRING.split(" ")
#     for i in f:
#         t1.append(len(i))
#     tup1 = tuple(t1)
#     return tup1


# demo = lenWords("Good morning")
# print(demo)


# def k2(str):
#     l1 = []
#     s0 = str.split(" ")
#     for i in s0:
#         l1.append(len(i))
#     tup0 = tuple(l1)
#     return tup0


# d = "I Love Islam."
# func0 = k2(d)
# print(func0)


# def get_input():
#     while True:
#         user_input = input("Enter a number between 5 and 9 (or type 'quit' to exit): ")

#         if user_input == "quit":
#             print("Exiting the program.")
#             return

#         try:
#             take_input = int(user_input)
#             if take_input < 5 or take_input > 9:
#                 raise ValueError("***Please input values between 5 and 9!***")
#             return take_input  # Valid input
#         except ValueError as ve:
#             print(ve)

# # Call the function
# user_value = get_input()
# print(f"You entered: {user_value}")

# try:
#     i = int(input("Enter the number: "))
#     print(i)
#     while i <= 38:
#         i = int(input("Enter the number: "))
#         print(i)

# except ValueError as e:
#     print(f"{e}")


# print("Done with the loop😁")



# def avgvl(*numbers):
#     num = eval(input("Enter the list of numbers: "))
#     numbers = tuple(num)
#     sum1 = 0
#     for i in numbers:
#         sum1 += i
#     k = sum1 / len(numbers)
#     return "The Average is := ", k
#
# c = avgvl()
# print(c)


# def namekb(**name):
#     print("hi!", name["fname"], name["mname"], name["lname"])
#
#
# namekb(
#     fname = input("Enter the first name: "),
#     mname = input("Enter the middle name: "),
#     lname = input("Enter the last name: ")
# )


# def avgrt(*numbers):
#     s = 0
#     for i in numbers:
#         s += i
#     return s / len(numbers)
#
#
# c = avgrt(10, 6, 17, 1, 99, 2)
# print(c)
#
#
# def avgvr(*numbers):
#     s = 0
#     for i in numbers:
#         s += i
#     # return sum / len(numbers)
#
#
# c = avgvr(10, 6, 17, 1, 99, 2)
# print(c)
#
#
# def avgve(*numbers):
#     s = 0
#     for i in numbers:
#         s += i
#     return 7
#     return s / len(numbers)
#     return 3
# # If we add more than 1 return statements, then only 1st will be executed/allowed. Rest are ignored.
#
#
# c = avgve(10, 6, 17, 1, 99, 2)
# print(c)
#
#
# def namekb(fname, mname, lname):
#     print("hi!", fname, mname, lname)
#
#
# f2name = input("Enter the first name: ")
# m2name = input("Enter the middle name: ")
# l2name = input("Enter the last name: ")
#
#
# namekb(f2name, m2name, l2name)


# def factorial(n):
#     while True:
#         if n == 1 or n == 0:
#             return 1
#         else:
#             return n * factorial(n-1)

#         cho = input("Do you want to try again? y/n :  ")


# f = int(input("Enter the num. for its factorial: "))
# print(factorial(f))



# def get_input():
#     while True:
#         user_input = input("Enter a number between 5 and 9 (or type 'quit' to exit): ")

#         if user_input == "quit":
#             print("Exiting the program.")
#             return

#         try:
#             take_input = int(user_input)
#             if take_input < 5 or take_input > 9:
#                 raise ValueError("***Please input values between 5 and 9!***")
#             return take_input  # Valid input
#         except ValueError as ve:
#             print(ve)

# # Call the function
# user_value = get_input()
# print(f"You entered: {user_value}")


# Walrus Operator
# while(user_input := input("Enter a number between 5 and 9 (or type 'quit' to exit): ")) if user_input == "quit":
#     print("Exiting the program.")
#     return

# # Calculator
# i = float(input("Enter the ist no. "))
# ii = float(input("Enter the ind no. "))

# query = input("What you want to? ")

# if query == "+":
#     print(i + ii)
# elif query == "-":
#     print(i - ii)
# elif query == "x" or query == "*":
#     print(i * ii)
# elif query == "/":
#     print(i / ii)
# else:
#     print("Please enter a valid usecase.\"")

# print("\nBye")


# for i in range(15):
#     if i == 10:
#         print("{skipping 10}")
#         continue
#     print(i)


# point = 0

# match point:
#     case (0, 0):
#         print("Origin")
#     case 0:
#         print("Origin")
#     case (x, 0):
#         print(f"X-Axis at {x}")
#     case (0, y):
#         print(f"Y-Axis at {y}")
#     case (x, y):
#         print(f"Point at ({x}, {y})")
#     case _:
#         print("No valid Co-Ordinates!")

# print(f"{'Syed Md Imdad': >19}")
# print(f"{'Syed Md Imdad': <19}")
# print(f"{'Syed Md Imdad': ^19}")
# print(len('Syed Md Imdad'))


# s = {8, 7, 12, "harry", [1, 2]}
# s = {8, 7, 12, "harry", (1, 2)}
# print(s)

# s = "harry, Imdad, Billu, True, 99, 34.87, and"
# print(s)

# for i in s:
#     print(i)



# e = int(input("Enter the Number for tables: "))

# for i in range(1, 11):
#     print(f"{e} * {i} = {e * i}")


# l = ["Harry", "Soham", "Sachin", "Rahul"]

# for i in l:
#     for o in i:
#         if o[0] == 'S':
#             print(f"Good Morning {i}!")
# # or can be written as like this:-

# for name in l:
#     if name.startswith("S" or "s"):
#         print(f"Hey! What's up {name}\\!")
# # this is more professional as well as efficient.


# e = int(input("Enter the Number for tables: "))

# i = 1
# while i < 11:
#     print(f"{e} * {i} = {e * i}")
#     i += 1


# n = int(input("Enter a number: "))
# sum1 = 0
# i = 0
# while i < (n+1):
#     sum1 = sum1 + i
#     i = i + 1

# print(sum1)


# Factorial
# def facto(n):
#     if n==1 or n==0:
#         return 1
#     else:
#         return n * facto(n-1)

# n = int(input("Enter a number for its factorial: "))

# print(facto(n))



# n = int(input("enter the number: "))

# for i in range(1, n + 1):
#     if n == 3:
#         print("*" * n)
#         print("*", "*")
#     elif n < 3:
#         print("*" * n)
#     elif n < 0:
#         print("Reboot your Brain!")
#     else:
#         print("*" * n)
#         print(f"* {' ' * (n - 4)} *")
#         # print("*" * n)


# e = int(input("Enter the Number for tables: "))

# for i in range(1, 11):
#     print(f"{e} * {11 - i} = {e * (11 - i)}")


# def celfah(n):
#     e = input("where do you want to convert? [cel/faht]: ")
#     if e == "cel":
#         return f"The temperature in celsius is: {((n - 32) / 9) * 5: .2f} degrees."
#     elif e == "faht":
#         return f"The temperature in farenheit is: {((n / 5) * 9) + 32: .2f} degrees"
#     else:
#         return "enter the correct option\\!"


# temp = float(input("Enter the temperature: "))
# conv = celfah(temp)
# print(conv)

# .2f vs round(arg, 2),  dekh lena. Ok


# def sumo(n):
#     if n == 1:
#         return 1
#     else:
#         return n + sumo(n - 1)

# n = int(input("Enter a number: "))
# print(sumo(n))

##################################################################################

import os


print(help(os))
