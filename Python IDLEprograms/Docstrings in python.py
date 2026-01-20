# Docstrings in Python:-
"""Python Docstrings are the string literals that
appear right after the definition of a function, method, class 
or module."""


def square(n):
    """Takes a number n & returns the square of n"""  # This is a docstring.
    return n ** 2


k = 5
print(square(k))
print(square.__doc__)

print('\n')


# Docstring is only when written just under the function name or just above the function body.

# Look at this carefully (See output!)
def demosq(n):
    print(n)
    """Takes a number n & returns the square of n"""  # Now, this is not a docstring.
    return n ** 2


ds = 7
print(demosq(ds))
print(demosq.__doc__)
