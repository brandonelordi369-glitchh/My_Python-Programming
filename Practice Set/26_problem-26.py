# Write a program that asks the user to enter a number and handles:
#   - ValueError if the input is not a number
#   - ZeroDivisionError if you try to divide by zero
#   Create a custom exception NegativeNumberError and raise it when the user enters a negative number.


class NegativeNumberError(Exception):
    pass


def example():
    '''
    This function takes two float arguments and divide the 1st number with the 2nd..
    '''
    print(example.__doc__)

    while True:
        try:
            a = float(input("Enter first number: "))
            if (a < 0): 
                raise NegativeNumberError("Negative numbers aren't allowed!")

            b = float(input("Enter second number: "))
            if (b < 0):
                raise NegativeNumberError("Negative numbers aren't allowed!")

            print(a/b)

        except ValueError:
            print("Hey! That wasn't a valid number. Please try again.")

        except ZeroDivisionError:
            print("No result!")

        except NegativeNumberError as ne:
            print(ne)

        except Exception as e:
            print(e)


example()
