# String formatting in Python:-
"""It can be done using the '.format()' method."""

letr = "Hi! my name is {} and I am from {}"
print(letr)

name = "Imdad"
country = "India"

print(letr.format(name, country))

print('\n')

txt = "For only {price: .2f} Dollars"
print(txt.format(price=49.0999))

# letr = "Hi! my name is {1} and I am from {0}"
# print(letr)

# name = "Imdad"
# country = "New Zealand"

# print(letr.format(country, name))

print('\n')


# f-strings in Python:-
print(f"Hey Bro! I'm from {country} & my name is {name}")

print('\n')

j = f"{2 * 30}"
print(type(j),j)

print('\n')

print(f"We use f-strings like this: Hey Bro! I'm from {{country}} & my name is {{name}}")

print('\n')

# txt = f"For only {price: .2f}"
# price = 49.09999               # name 'price should be defined before the f-string.
# print(txt)                     # otherwise it will give error.

price = 49.09999
txt = f"For only {price: .2f} $"
print(txt)

"""NOTE: If I write 'price: .2f', then it will take only two Decimal places. Refer O/P"""
