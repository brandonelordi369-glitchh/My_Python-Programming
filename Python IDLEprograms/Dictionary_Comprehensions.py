# Just like List-Comprehension, we can also do Dictionary-Comprehension..
# do remember that you can only use curly-braces {}, can't initialize with dict()..
# However, you can build the same dictionary using dict() with a generator of key-value pairs:

print("the table of 5")

table_of_five = {x: 5 * x for x in range(1, 11)}
print(table_of_five, "\n")

print("Using dict() initialization ~")
table_dict = dict((x, 5 * x) for x in range(1, 11))
print(table_dict)
