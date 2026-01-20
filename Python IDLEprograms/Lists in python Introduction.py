# Lists are ordered collection of data items.
l = [1, 3, 7, 6]

print(l)
print(type(l))

print('\n')
# Lists are mutable datatype.

marks = [15, 17, 20]

print(marks)

print('\n')

lt = [13, 7, "Haris", True]
"""A single list can contain items of 
different datatypes."""

print(lt)

print('\n')


# List Index:-

'''Positive indexing'''

print(marks[0])
print(marks[1])
print(marks[2])

print('\n')

print(lt[0])
print(lt[1])
print(lt[2])
print(lt[3])

print('\n')

'''Negative indexing'''

lk = [92, 65, 2, 9, 47]

print(lk)

print(len(lk))
print(lk[-3])
print(lk[len(lk) - 3])
print(lk[5 - 3])
print(lk[3 - 5])

print('\n')


# Check whether an item is present in the list:-

if "Haris" in lt:
    print("Yes")
else:
    print("No")

print('\n')

if 99 in lt:
    print("Yes")
else:
    print("No")

print('\n')


# Check whether an item is present in the string:-

if "ari" in "Haris":
    print("Yes")
else:
    print("No")

print('\n')

if "arry" in "Haris":
    print("Yes")
else:
    print("No")

print('\n')


# Range of Index:-

"""This same as we have done in Strings.
Refer to my 'string slicing & operations on strings.py' 
for more."""

# Jump Index:-

hl = [6, "Imdad", 7, 29, 4, 62, 74, 6]

print(hl)
print(len(hl))

print(hl[1:7:2])
print(hl[:8:3])

'''neeche diye gye slicing ko observe kro, kaise output milega?
descending slicing nhi hoti, samjhe! Achha.'''
print(hl[-3:-5])
print(hl[len(hl)-3:len(hl)-5])
print(hl[5:3])

print(hl[:8:-3])

print('\n')


# List Comprehension:-
"""It means you're generating a list 'on the fly'."""

lst = [i for i in range(5)]
print(lst)

print(len(lst))
print(lst[2])

print('\n')

lst1 = [i*i for i in range(10) if i % 2 == 0]
print(lst1)
