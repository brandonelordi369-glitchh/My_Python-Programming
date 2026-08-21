# str1 = "/run/media/halcyon/7d2f3c37-2ab3-4360-9b5e-d10b3ebcf93b/HardDD backup/P.Gram & Code/PYTHON-PROGRAMMING/Python IDLEprograms/test1.py"

# vowels= "aeiou"
# count = 0
# for i in str1.lower():
#     if i in vowels:
#         count += 1
# print(count)

## 2nd method (more pythonic)
# count = sum (1 for i in str1.lower() if i in vowels)
# print(count)


# stinp = input("Enter a string: ")
# if stinp == stinp[::-1]:
    # print("yes the string is a palindrome")
# else :
    # print("Nope the string isn't a palindrome")


# def fibonacci(x):
#     if x == 0 or x== 1:
#         return x

#     return fibonacci(x-1) + fibonacci(x-2)

# print(fibonacci(8))

# def add(a, b):
#     # global z
#     c = a + b
#     z = 4
#     return c

# z = 9
# print(add( 3, 5))
# print(z)

# def make_full_name(fname, lname):
    # return f"{fname} {lname}"
# 
# print(make_full_name("Anshuman", "Karna"))

# add = lambda a, b: a+b
# print(add(3, 5))


# squar = lambda x: x**2
# list2 = [1, 2, 3 ,4 ,5]
# print(list(map(squar, list2)))


# def faactorial(n):
    # if n == 0 or n==1:
        # return 1
    # return n* faactorial(n-1)
# 
# print(faactorial(6))

# comp = list(5 * i for i in range(1, 11))
# print(comp)


# my_set1 = {1, 2, 3, 3, 4}
# print(my_set1)

# my_set1.add(5)
# my_set1.remove(2)
# print(my_set1)


# Given a dictionary of products and their prices, find the product with the highest price.
# products = {
    # "Laptop": 65000,
    # "Mouse": 500,
    # "Keyboard": 1200,
    # "Monitor": 15000,
    # "Phone": 35000
# }
# 
# expensive_product = None
# highest_price = 0
# 
# for product in products:
    # price = products[product]
# 
    # if (price > highest_price):
        # highest_price = price
        # expensive_product = product
# 
# print(expensive_product, highest_price, sep="\n")



# class Employee:
#     company = "DataBricks"

#     def __init__(self, name, salary, bond, company = "DataBricks"):
#         self.name = name
#         self.salary = salary
#         self.bond = bond
#         self.company = company

#     def get_salary(self):
#         return self.salary

#     def get_info(self):
#         print(
#             f"The name of the employee is {self.name}.\n"
#             f"He currently has contract with {self.company} company for {self.bond} years."
#         )


# emp1 = Employee("I m dad", 100, 5)
# emp1.get_info()
# print(emp1.get_salary())

# print(Employee.company)
# print(f"{emp1.company}\n")

# emp2 = Employee("Superman", 101, 8, "BYD")
# emp2.get_info()
# print(emp2.get_salary())

# print(f"{emp2.company}\n")
# print(type(emp2))


# def decorator(func):
#     def wrapper():
#         print("I'm about to execute a function..")
#         func()
#         print("Successfully executed the function./")
#     return wrapper

# @decorator
# def say_hello():
#     print("Hello!")

# # f = decorator(say_hello)
# # f()
# say_hello()


# def finally_example():
#     while True:
#         try:
#             raise TypeError
#         except:
#             raise ValueError
#         else:
#             raise IndexError

#         finally:
#             print("finally executed..")


# finally_example()


# def very_slow_function():
#     print("Something//...")
#     print("Something//...")
#     print("Something//...")
#     print("Something//...")
#     return 9

# a = very_slow_function()
# if a > 1:
#     print(a)
# else:
#     print("It's not greater than 10.")

# print()

# # Walrus Operator
# if ((b:= very_slow_function()) > 1):
#     print(b)
# else:
#     print("It's not greater than 1.")


