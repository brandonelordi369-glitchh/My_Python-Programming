def average(x, y):
    avg = (x + y) / 2
    print(avg)


# def name(fname=input("enter your first name-"), mname=input("enter your middle name-"),
#          lname=input("enter your last name-")):
#     GreetName = "Hello!", fname, mname, lname
#     print(GreetName)


def name(fname, lname):
    print("hello!", fname, lname)


"""xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"""


average(2, 3)

print("\n")


# Default Arguments :-


def averageD(x=5, y=6):
    avg = (x + y) / 2
    print(avg)


averageD()
averageD(1, 3)

averageD(4)  # x=4 ho gya hai, lekin jo 'y' tha  vo default hi rahega i.e. y=6. Ok.
averageD(y=9)  # y=9 ho gya hai, lekin jo 'x' tha  vo default hi rahega i.e. x=5. Ok.

print('\n')

name(fname="md", lname="yeasin")
name(fname="syed", lname="imdad")


print('\n')


# Keyword Arguments:-

averageD(y=7, x=8)  
# agar Keyword arguments use krte ho to order ki chinta nhi krni padti,
#'y' ko pehle likh skte ho 'x' se, ok.

print('\n')


# Required Arguments:-
'''It is necessary to pass the arguments, In the correct positional order & the
no. of arguments passed should match with actual function definition.'''


def avgr(a, b, c=5):
    avg = (a + b + c) / 3
    print(avg)

"""here 'a' & 'b' are required argument, you have feed 'a' & 'b' some value.
If you also feed 'c' it will be taken & if you don't feed 'c' the default value will be taken."""


# avgr()  # It will throw an error.
avgr(a=4, b=5)
avgr(4, 6)  # yaha pe a=4 aur b=6 ho gaya.

print('\n')


# Variable-Length Arguments:-

def avgvl(*numbers):
    # print(type(numbers))  # <class 'tuple'>
    sum = 0
    for i in numbers:
        sum += i
    k = sum / len(numbers)
    print("The Average is := ", k)


avgvl(10, 6, 17, 1, 99, 2)

print('\n')


def namevl(*name):
    print("Helloo!", name[0], name[1], name[2])


namevl("Jam", "hero", "babu")

print('\n')


# keyword arbitaray Arguments:-:


def namekb(**name):
    print("hi!", name["fname"], name["mname"], name["lname"])


namekb(mname="md", lname="imdad", fname="syed")

print('\n')


# Return Statement:-

"""return mtlab wapas chale jao iss value ko leke."""
"""Return means take this value and go back."""


def avgrt(*numbers):
    s = 0
    for i in numbers:
        s += i
    return s / len(numbers)
    

c = avgrt(10, 6, 17, 1, 99, 2)
print(c)

print('\n')


def avgvr(*numbers):
    s = 0
    for i in numbers:
        s += i
    # return sum / len(numbers)


c = avgvr(10, 6, 17, 1, 99, 2)
print(c)

print('\n')


def avgve(*numbers):
    s = 0
    for i in numbers:
        s += i
    return 7
    return s / len(numbers)
    return 3
# If we add more than 1 return statements, then only 1st will be executed/allowed. Rest are ignored.


c = avgve(10, 6, 17, 1, 99, 2)
print(c)


"""In line no. 92, (*name)- <class 'tuple'>.
In line no. 104, (**name)- <class 'dict'>."""
