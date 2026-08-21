from functools import reduce

# Arguments
def summing(*args):
    print(args)
    return reduce(lambda x, y: x+y, args)

print(summing(1, 2, 3))


print()

# Keyword Arguments
def grade(**kwargs):
    for key in kwargs.keys():
        print(f"{key} got {kwargs[key]} grade.")

result = grade(Brandon="A", Vaykartana="O")
