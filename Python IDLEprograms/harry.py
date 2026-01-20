def welcome():
    print("Hey you are welcome my friend!")

Imdad = "A strong man is strongest alone."


def add(a, b):
    return a + b


def diff(a, b):
    return a - b


print(__name__)
if __name__ == "__main__":
    print("This is a simple calculator!")
    num1 = int(input("Enter first number:"))
    num2 = int(input("Enter second number: "))
    print(f"The sum of two numbers is: {add(num1, num2)}")
    print(f"The difference of two numbers is {diff(num1, num2)}")

