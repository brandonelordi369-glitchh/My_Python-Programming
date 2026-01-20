x = 5  # global variable.

def hrlo():
    # global x
    x = 4  # local variable.
    y = 10
    return f"The local x is {x}"


c = hrlo()
print(c)
print(f"The global x is {x}")

# print(y)  # error! because 'y' is a localvariable & is not accessible outside of the funcn.
