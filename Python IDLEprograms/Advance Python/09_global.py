a = 89
b = 77

def fun(): 
    global a
    a = 3
    b = 0
    print(a)
    print(b)
    print()


fun()  # Function call 😉.
print(a)
print(b)


# ‘global’ keyword is used to modify the variable outside of the current scope.
