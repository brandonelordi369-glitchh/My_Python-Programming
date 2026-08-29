# Write a decorator timer that calculates how long a function takes to execute.
# Test it with a function that sums numbers from 1 to 1,000,000.

from functools import reduce
from time import time

def timer(func):
    def wrapper():
        t1 = time()
        func()
        t2 = time()
        return t2 - t1
    return wrapper
    
@timer
def sums():
    summing = lambda a, b: a+b
    return reduce(summing, tuple(i for i  in range(1, 1000001)))


print(sums())
