from functools import reduce

l = [1, 2, 3, 4, 5]


# MAP
# map applies a function to all the items in an input_list.

squared = lambda x: x * x

sqlist = map(squared, l)
print(list(sqlist))


# Filter Example
# Filter creates a list of items for which the function returns true

def even(n):
    '''
    if (n % 2 == 0):
        return True 
    return False
    '''
    return (n % 2 == 0)

onlyEven= filter(even, l)
print(list(onlyEven))

sirfEven = filter(lambda n: n % 2 == 0, l)
print(list(sirfEven))

# Reduce Example
# Reduce applies a rolling computation to sequential pair of elements.

def sumo(a, b):
    return a + b

mulo = lambda x,y:x*y

print(reduce(sumo, l))
print(reduce(mulo, l))


# NOTE:- ChatGPT se refer kiya kro bro.
