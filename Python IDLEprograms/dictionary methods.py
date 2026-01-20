dict1 = {
    # id => employee
    1001: "Imdad",
    1002: "Zaki",
    1003: "Clarke",
    1012: "Sachin"
}
print(dict1, type(dict1))

print('\n')


# 1) .update()
"""
This method updates the value of the key provided to it if the item 
already prent in the dictionary, else it creates a new key-value pair.
"""
ep = {1013: "KKD", 1015: "", 1020: "Saqlain_Khan"}
dict1.update(ep)
print(dict1)

dict1.update({1015: "Azharji"})
print(dict1)
print(ep)

print('\n')


# Removing items from dictionary:-
"""There are few methods that we can use to remove items from dictionary."""

# 2) .clear()
"""
This method removes all the items from the list.
"""
print(ep)
ep.clear()
print(ep)

print('\n')


# 3) .pop()
"""
This method removes the key-value pair whose key is is passed as a parameter.
"""
print(dict1)
dict1.pop(1012)
print(dict1)

print('\n')


# 4) .popitem()
"""
This method removes the last key-value pair from the dictionary.
"""
info1 = {1: 'Superman', 2: 'batman', 3: 'Clarke', 4: 'ironman', 5: 'Thor'}
print(info1)
info1.popitem()
print(info1)

print('\n')


# 5) del
"""
We can use the del keyword to remove a dictionary item.
If key is not provided, then the del keyword will delete the dictionary entirely.
"""
print(info1)
del info1[4]
print(info1)

del info1
# print(info1)  # error dega kyunki dictionary delete ho chuki hai puri.

print('\n')


# BONUS TIP 😀:-
"""
hamesha internet mein latest pyhton ke documentation ko dekhte rha kro, kuch more & new methods aate rahenge.
"""

DATE = 'June 21, 2024'
TIME = "17:14"

print("BONUS TIP dekhna mat bhoolna, \nbyee!")
