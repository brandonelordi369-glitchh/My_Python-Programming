# Ist way :-


def sum1(a, b):
    return a + b


def avg(n, x):
    return sum1(n, x) / 2


print(avg(2, 5))

print('\n')


# IInd way :-


def average(n, x):
    def sum2(a, b):
        return a + b
    return sum2(n, x)/2


print(average(7, 17))
