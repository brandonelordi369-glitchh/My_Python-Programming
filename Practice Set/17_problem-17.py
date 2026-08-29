# A list contains the multiplication table of 7. write a program to convert
# it to vertical string of same numbers.


# l = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]

# l = str(l)

# str_table = "\n".join(l)
# print(str_table)


table = [str(7*i) for i in range(1, 11)]

s = "\n".join(table)
print(s)
