# Dictionaries :-
"""
Dictionaries are ordered collection of data items. They store multiple items 
in a single variable. Dictionary items are key-value pairs within curly brackets.
"""

dict1 = {
    # id => employee
    1001: "Imdad",
    1002: "Zaki",
    1003: "Clarke",
    1012: "Sachin"
}
print(dict1, type(dict1))

dic = {"Imdad": "Entrepreneur", "Clarke": "ML Engineer", "Zaki": "Developer", "Sachin": "Athlete"}
print(dic, type(dic))

print(dict1[1001], dic["Clarke"], sep=": ")

print('\n')


# Accessing Dictionary items :-

# 1) accessing single values -
"""
values in a dictionary can be accessed using keys. We can access dictionary 
values by mentioning keys either in square brackets or by using get method.
"""
print(dic)

print(dic["Sachin"])
print(dic.get("Sachin"))

# print(dic['KKDhello'])  # error dega because 'KKDhello' name ki koi Key nhi hai Dictionary 'dic' mein.
print(dic.get('KKDhello'))  # error NAHI dega, instead wo 'None' return krega.

print('\n')


# 2) accessing multiple keys -
print(dic.keys())  # Ist way.

for i in dic.keys():  # 2nd way -> keys ko iterate krlo. 
    print(i)

print('\n')


# 3) accessing multiple values -
print(dic.values())  # Ist way.


# IInd way -> values ko iterate krlo.
for i in dic.keys():  # ist way to iterate values.
    print(dic[i])

for i in dic.values():  # iind way to iterate values.
    print(i)

print('\n')

# another method👇
for i in dic.keys():
    print(f"The value corresponding to key '{i}' is '{dic[i]}'.")

print('\n')


# 3) accessing keys -
print(dict1)
print(dict1.keys())

print('\n')


# 4) accessing key-value pairs -
print(dict1.items())
print(dic.items())

print('\n')

print("In dictionary 'dict1', ")
for key, value in dict1.items():
    print(f"The value corresponding to the key '{key}' is '{value}'.")

print('\n')


# An Empty dictionary:-
""""""
ept = {}
print(ept, "This is an empty Dictionary.", sep=" ==> ")

print('\nbyee!')
