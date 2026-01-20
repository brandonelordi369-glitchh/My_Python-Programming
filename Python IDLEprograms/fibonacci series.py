# Fibonacci sequence

def fibo(n):
    """* Fibonacci Sequence *"""
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibo(n - 1) + fibo(n - 2)


def frrange():
    print(fibo.__doc__)

    n = int(input("Enter a range of number: "))

    for i in range(n):
        try1 = fibo(i)
        print(try1)


def frnum():
    print(fibo.__doc__)

    n = int(input("Enter a number: "))
    try2 = fibo(n)
    print(try2)


def choose():
    print(fibo.__doc__)
    
    a = input("What do you want to do? [range / number] r or n: ")
    if a == "r":
        return frrange()
    elif a == "n":
        return frnum()



try3 =  choose()
