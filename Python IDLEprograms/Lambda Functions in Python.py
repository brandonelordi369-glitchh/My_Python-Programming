# def double(x):
#     return x * 2


double = lambda x: x * 2
cube = lambda x: x ** 3
avg = lambda x, y: (x + y) / 2


def appl(fx, value):
    return 6 + fx(value)


print(double(5))
print(cube(5))
print(avg(3, 5))

print(appl(cube, 7))

print(appl(lambda x: x * x, 2))


"""Lambda functions can also include multiple statements, but they are limited to a single expression. For example:"""
# Lambda function to calculate the product of two numbers,
# with additional print statement
lambda x, y: print(f'{x} * {y} = {x * y}')
"""In the above example, the lambda function includes a print statement,
but it is still limited to a single expression."""
