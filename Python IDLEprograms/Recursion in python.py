# Recursion :-
"""recursion is the process of defining something in terms of itself."""

# Python Recursive Functions :-
"""In Python, we know that a function can call other functions. It is even 
possible for the function to call itself. These types of construct are termed 
as recursive functions."""


# for Factorial number :-
# eg. 5! = 5 * 4 * 3 * 2 * 1 = 120


def factorial(n):
    if n == 1 or n == 0:
        return 1
    else:
        return n * factorial(n - 1)

# Observe that for 'n', factorial(n) = n * factorial(n - 1)


k = int(input("Enter your no. for factorial: "))
print(factorial(k))

print('\n')


# for Fibonacci Sequence :-

# f(0) = 0
# f(1) = 1
# f(2) = f(1) + f(0)

# f(n) = f(n - 1) + f(n - 2)


def fibb(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibb(n - 1) + fibb(n - 2)


z = int(input("Enter your no. for fibonacci number: "))
print(fibb(z))
