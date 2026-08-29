# Write a function sum_all(*args) that accepts any number of integers and returns their sum.

from functools import reduce


def sum_all(*args):
    return reduce(lambda a, b: a + b, args)


print(sum_all(32, 5, 6, 9))
