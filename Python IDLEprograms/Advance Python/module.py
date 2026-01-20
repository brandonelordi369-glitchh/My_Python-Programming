def myFunc():
    print("Hello world!")


myFunc()
print(f"__name__ = {__name__}")


if __name__ == "__main__":
    # If this code is directly executed by running the file it's present in..
    print("We are directly running this code")


if __name__ != "__main__":  # Could have used 'elif' here\.
    # If this code is NOT directly executed by running the file it's present in..
    print("We are running this code by importing it.")

