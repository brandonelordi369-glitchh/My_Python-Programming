tup = (1, 3, 4, "Blue", 7.0, True)
print(tup, type(tup))

tup1 = (3,)
print(tup1, type(tup1))

# Tuple is a immutable datatype.

print('\n')


# Indexing in Tuple:-
"""Same as we have done in Strings & Lists."""


# Check for an item:-

print("Is 'Blue' present in 'tup'?")

if "Blue" in tup:
    print("Yes, 'Blue' is present.")
else:
    print("No, 'Blue' is not present.")

print('\n')


print("Is 'Black' present in 'tup1'?")

if "Black" in tup1:
    print("Yes, 'Black' is present.")
else:
    print("No, 'Black' is not present.")

print('\n')


# Range of Index (Slicing):-
"""We can do 'slicing' of 'tuple'.
After slicing, Python returns a new 'tuple'.
So the existing tuple doesn't change."""

tup3 = tup[1:4]
print(tup3)
