# Set is a collection of well-defined objects.

# Sets in Python :-
"""Sets are unordered collections of data items. They store multiples 
items in a single variable. Set items are separated by commas & 
enclosed within curly brackets. Sets are Immutable.
Sets DO NOT contain Duplicate Items."""

info = {"Imdad", 17, True, 17, "DC", 1938}
print(info, type(info))

# Here we see that the items of Set occur in random order & hence they can't be accessed using index numbers.

print('\n')


# for empty set :-
s = {}
print(s, type(s), "😀😃")

d = set()
print(d, type(d), "🙃😉")

print('\n')


# Accessing set items :-

for i in info:
    print(i)

# Byee.
