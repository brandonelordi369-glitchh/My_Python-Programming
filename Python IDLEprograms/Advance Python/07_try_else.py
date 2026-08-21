# Sometimes we want to run a piece of code when try was successful.

# try:
#     a = int(input("Hey, Enter a number: "))
#     print(a)

    
# except Exception as e:
#     print(e) 


# else:
#     print("I am inside else")
#     # This will run only when 'try'-block runs successfully _without error.


def example():
    '''
    This function takes two float arguments and divide the 1st number with the 2nd..
    '''
    print(example.__doc__)

    while True:
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print(a/b)

        except TypeError:
            print("This' a typeError..")

        except ValueError:
            print("Hey! That wasn't a valid number. Please try again.")

        except ZeroDivisionError:
            print("No result!")

        except Exception as e:
            print(e)

        else:
            print("I am inside else..")


example()
