def calculateGmean(x, y):
    mean = (x * y) / (x + y)
    print(mean)


def isgreater(x, y):
    if x > y:
        print("Ist number is Greater than II.")
    elif x < y:
        print("IIst number is Greater than I.")
    else:
        print("Both numbers are equal.")


def islesser():
    pass


a = 9
b = 7
# gmean1 = (a * b) / (a + b)
# print(gmean1)
calculateGmean(a, b)
isgreater(a, b)

print('\n')

c = 0
d = 4
# gmean2 = (c * d) / (c + d)
# print(gmean2)
calculateGmean(c, d)
isgreater(c, d)

print('\n')

v = 88
b = 88
calculateGmean(v, b)
isgreater(v, b)

print('\n')
