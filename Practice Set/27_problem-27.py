# Use map() to convert [1, 2, 3, 4, 5] into their cubes.
# Use filter() to get only even numbers from [10, 11, 12, 13, 14].
# Use reduce() from functools to find the product of all elements in [1, 2, 3, 4].

from functools import reduce


list_1 = [1, 2, 3, 4, 5]
cubic_list = map(lambda x: x**3, list_1)
print(list(cubic_list))

print()

list_2 = [10, 11, 12, 13, 14]
even_list = filter(lambda x: x%2==0, list_2)
print(list(even_list))

print()

list_3 = [1, 2, 3, 4]
product = reduce(lambda x, y: x*y, list_3)
print(product)
