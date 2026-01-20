l = [11, 12, 3, 8, 57, 98, 4]
print(l)

print('\n')


"""-:List Methods:-"""

#1 len() function
'''It returns the length of the list.'''

print(len(l))

print('\n')


#2 list()
a = "Hello! 123"  # the space b/w 'Hello!' & '123' is also counted as an element. See O/P.
print(a)
print(type(a))

a2 = list(a)
print(a2)
print(type(a2))

print('\n')


#3 .sort()
'''list will be sorted in ascending order. (By default)'''

l.sort()
print(l)

l.sort(reverse=True); '''list will be sorted in descending order.'''
print(l)

print('\n')


#4 .reverse()
'''It just reverse our original list.'''

l1 = [11, 12, 3, 8, 57, 98, 4]
print(l1)

l1.reverse()
print(l1)

print('\n')


#5 .index()
'''This method returns the index of the first occurrence of the list item.'''

l2 = [11, 12, 3, 8, 57, 3, 3, 98, 4, 3]
print(l2)

k = l2.index(3)
print(k)

print('\n')


#6 .count()
'''It returns the count of the no. of occurrence of the item that you passed
as argument. If the given item is not in the list, it returns zero.'''

j = l2.count(3)
print(j)

print('\n')


#7 .copy()

lst = [32, 9, 65, 2, 74]
print(lst)
mn = lst
mn[0] = 2
print(lst);  """Observe it carefully & see O/P."""

print('\n')

'''Now look at this one!'''

lst2 = [23, 9, 75, 2, 84]
print(lst2)
m = lst2.copy()
m[0] = 1
print(lst2)
print(m)

print('\n')


#8 .append()
"""This method adds only one item at a time to the end of the list."""

lt = [13, 7, "Haris", True]
print(lt)

lt.append(88)
print(lt)

# lt.append(88, 7)  # It will give error.
# print(lt)

print('\n')


#9 .extend()
"""This method adds multiple elements (of any datatype, Given In The Form of a List) 
to the end of the list."""

t2 = ["jam", 9, 2, {'key': 'value'}]
print(t2)
lt.extend(t2)
print(lt)

print('\n')


#10 .insert()
"""This method insert an item at a given index."""

lk = [7, 13, "KkD", False]
print(lk)

lk.insert(3, 899)  # This will insert '899' at index '3'.
print(lk)

print('\n')


#11 .pop()
"""It removes an element from the given index in the list
& returns a value - the item being deleted."""

t = [73, 5, 65, 8, 6]

t.pop(3)
print(t.pop(3))
print(t)

print('\n')


#12 .remove()
"""It removes the first occurrence of given item from the list.
(It does not return anything.)"""

t2 = [73, 5, 65, 8, 6]

t2.remove(5)
# print(t2.remove(5))  # error dega.
print(t2)

print('\n')


#13 sorted()
"""It creates a new list containing a sorted version of the list 
passed to it as argument. It does not modify the original list."""

ls = [37, 4, 56, 8, 74, 3, 36]
print(ls)

sval = sorted(ls)  # sorting in ascending order.
print(sval)

sval = sorted(ls, reverse=True)  # sorting in descending order.
print(sval)

print('\n')

print(ls)

print('\n')


#14 min(), max(), sum()

print(min(ls))

print(max(ls))

print(sum(ls))
