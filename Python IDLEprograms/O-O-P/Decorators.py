def greet(fx):
    def mfx(*args, **kwargs):
        print("Welcome back!")
        fx(*args, **kwargs)
        print("Thanks for using this function.")
    return mfx



@greet
def hello():
    print("Hello world!")


# @greet
def add(a, b):
    print(a + b)


hello()

x = int(input("enter first number: "))
y = int(input("enter second number: "))


greet(add)(x, y)
# add(1,2)
