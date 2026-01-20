from functools import reduce  # This is for 'reduce' function.

l = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
print(l)


'''MAP'''

# def cube(x):
#     return x ** 3


# newl = []
# for item in l:
#     newl.append(cube(item))

# newl = list(map(cube, l))


newl = list(map(lambda x: x ** 3, l))

print(newl)


'''FILTER'''

# def filter_function(a):
#   return a>4

# newnewl = list(filter(filter_function, l))
# print(newnewl)

fiill = tuple(filter(lambda a: a > 4, l))

print(fiill)



'''REDUCE'''

# from functools import reduce


# def mysum(x, y):
#   return x + y


# sum = reduce(mysum, l)

sum = reduce(lambda x, y: x + y, l)

print(sum)
