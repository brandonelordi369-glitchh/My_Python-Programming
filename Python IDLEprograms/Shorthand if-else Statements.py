a = 330
b = 400

print("A") if a > b else print("=") if a == b else print("B")

print('\n')


c = ("A") if a < b else print("=") if a == b else print("B")
print(c)

print('\n')


# This can be written as:
if a > b:   # or a < b
    print("A")
elif a == b:
    print("=")
else:
    print("B")
