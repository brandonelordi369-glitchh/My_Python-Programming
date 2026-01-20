# New operators | and |= allow for merging and updating dictionaries.

dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}
merged = dict1 | dict2  # Merge operator used.
print(merged)

print()

dicc0 = {'name': "Ken", 'rno': 3}
print(dicc0)
dicc1 = {'occ': "Darht Invader", 'kill': 234}
print(dicc1)

dicc0 |= dicc1  # Update operator used.
print(dicc0)
