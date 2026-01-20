# Joining Sets :-

# 1) .union() & .update()

s1 = {1, 2, 2, 3, 5, 6}
s2 = {4, 4, 7, 8, 6, 9}
ss = s1.union(s2)
print(ss)
print(s1, s2, sep=", ")

print('\n')

s1.update(s2)
print(s1)
print(s1, s2, sep=", ")

print('\n')

# cities1 = set("Tokyo", "Madrid")    # It will give error. The 'set()' function can only be used for an empty set.
# print(cities1, type(cities1))  # You have to write in the correct/original Set format. (Use curly bracket '{}' method)

cities1 = {"Tokyo", "Madrid", "Berlin", "Delhi"}
cities2 = {"Tokyo", "Seoul", "Kabul", "Madrid"}
cities3 = cities1.union(cities2)
print(cities3)
print(cities1, cities2, sep=", ")

print('\n')

cities2.update(cities1)
print(cities2)
print(cities1, cities2, sep=", ")

print('\n')


# 2) .intersection() & .intersection_update()

citi1 = {"Dublin", "Filistine", "Berlin", "Delhi"}
citi2 = {"Dublin", "Seoul", "Kabul", "Filistine"}
citi3 = citi1.intersection(citi2)
print(citi3)
print(citi1, citi2, sep=", ")

print('\n')

citi1.intersection_update(citi2)
print(citi1)
print(citi1, citi2, sep=", ")

print('\n')


# 3) .symmetric_difference() & .symmetric_difference_update()
"""
The symmetric_difference() & symmetric_difference_update() methods prints 
only items that are not similar to both the sets.
The symmetric_difference() method returns a new set whereas the 
symmetric_difference_update() method updates into the existing set from another set.
"""

set1 = {"India", "Finland", "Canada", "Japan"}
set2 = {"Japan", "Ireland", "Sri Lanka", "Canada"}
set3 = set1.symmetric_difference(set2)
print(set3)
print(set1, set2, sep=", ")

print('\n')

set2.symmetric_difference_update(set1)
print(set2)
print(set1, set2, sep=", ")

print('\n')


# 4) .isdisjoint()
"""
Remember disjoint sets in mathematics.
This method returns True if the sets are disjoint, else it returns False.
"""

st1 = {1, 2, 3, 4, 5, 6}
st2 = {7, 3, 9, 8}
st3 = {7, 8, 9, 10, 11}
print(st1.isdisjoint(st2))
print(st1.isdisjoint(st3))

print('\n')


# 5) .issuperset()
"""
Remember super sets in mathematics.
This method returns True if the sets fulfils the concept of superset, else it returns False.
"""

sf1 = {1, 2, 3, 4, 5, 6, 7, 9, 8, 10, 11, 12}
sf2 = {2, 7, 5, 9, 3}
sf3 = {0, 1, 2, 3}
print(sf1.issuperset(sf2))
print(sf1.issuperset(sf3))

print('\n')


# 6) .issubset()
"""subset toh pata hi hoga yar 😃"""

print(sf2.issubset(sf1))
print(sf1.issubset(sf2))
print(sf3.issubset(sf1))

print('\n')


# 7) .add()
"""Adds a single item to the set."""

asd = {"barabanki", "lucknow", "kolkata", "hyderabad"}
print(asd)
asd.add("Rafah")
print(asd)

print('\n')


# 8) .update()
"""Adds multiple items to the set."""

print(asd)
asd2 = {"Jaunpur", "Asansol", "Madras"}
asd.update(asd2)
print(asd)

print('\n')


# 9) .remove()/.discard()
"""
Both methods used to remove items from Set.
The main difference b/w them is that if we try to delete 
an item which is not present in the Set, then .remove() 
raises an error, whereas .discard() does not raise any error.
"""
print(asd)

asd.remove("kolkata")
print(asd)

print('\n')

asd.discard("Jaunpur")
print(asd)

# asd.remove("Imdad")  # error dega.
asd.discard("Imdad")  # error nhi dega.
print(asd)

print('\n')


# 10) .pop()
"""
This method removes the last item of the Set but the catch is that 
we don't know which item gets popped as sets are unordered.
However, you can access the popped item if you assign the pop() 
method to a variable.
"""
city1 = {"Auckland", "Wellington", "Paris", "Dubai", "Riyadh", "Rome"}
print(city1)

item = city1.pop()

print(city1)
print(item)

print('\n')


# 11) del
"""==> 'del' is not a method, rather it is a keyword which deletes the entire Set."""
print(city1)

del city1
# print(city1)  # error dega because the Set named as 'city1' is deleted.

print('\n')


# 12) .clear()
"""This method clears all items in the Set & gives an empty set."""

k2 = {7, 6, 4, 7, 12, 63, 9}
print(k2)

k2.clear()
print(k2)

print('\n')


# Check if an item present in the Set:-
info = {"Imdad", True, 88, 3, "Finland"}

if True in info:
    print("yes i m true.")
else:
    print("didn't know about myself.")

print(info, "\nByee!")
