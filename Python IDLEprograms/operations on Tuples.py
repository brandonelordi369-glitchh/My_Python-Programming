# Manipulating Tuples:-

countries = ("New Zealand", "India", "U.S.A.", "Russia", "Austrailia", "Finland")
print(countries, type(countries))

temp = list(countries)
temp.append("South Africa")  # add item.
temp.pop(3)                  # remove item.
temp[2] = "Turkey"           # change item.
print(temp, type(temp))

countries = tuple(temp)
print(countries, type(countries))

print('\n')


# Concatenating tuples:-
"""You can concatenate two Tuples easily."""

food = ("Jam", "Butter", "Milk")   # dhyan do!
food2 = ("Bread", "Ghee", "Rotis")
food = food + food2                # dhyan do!
print(food)

print('\n')


# Tuple Methods:-
"""As Tuple is immutable datatype, it has limited
built-in functions/methods."""

# .count()

t = (1, 2, 3, 3, 44, 3, 45, 3, 67)
res = t.count(3)
print("Occurrences of '3' in tuple 't' is:", res)

print('\n')


# .index()

t = (1, 2, 3, 3, 44, 3, 45, 3, 67)
ind = t.index(3)
print(ind)
"""NOTE:- This method raises a ValueError if the element is not found in the Tuple."""

print('\n')

inp = t.index(3, 4, 8)
print(inp)

print('\n')


# len()
print(len(t))

print('\n')


# min(), max(), sum()

print(min(t))

print(max(t))

print(sum(t))

print('\n')


# sorted()
"""The 'sorted()' function can take argument of any iterable sequence type 
like lists, tuples etc., but it returns always a sorted List."""

sval = sorted(t)
print(sval)

svlr = sorted(t, reverse=True)
print(svlr)

print('\n')


# tuple()

k = tuple()  # it will create an empty tuple.
print(k)

k1 = tuple("IMDad")
print(k1)


# hurrau
'''Hurray!!!'''
