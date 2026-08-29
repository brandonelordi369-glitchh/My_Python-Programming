# Combine a decorator with *args and **kwargs support so it can wrap any function regardless of its parameters.

from functools import wraps


def mydecorator(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Before Function..")
        result = func(*args, **kwargs)
        print(result)
        print("..After Function.")
    return wrapper


@mydecorator
def add(a, b):
    """This function takes two float arguments and adds them."""

    return a + b


@mydecorator
def display_details(**kwargs):
    """This function takes data and stores them as key-value pairs in dictionary."""

    for key, value in kwargs.items():
        print(f"{key}: {value}")


print(add.__doc__)
add(9, 4)

print()
print(display_details.__doc__)
display_details(name="Brandon Harris", age=25, city="Wellington")
