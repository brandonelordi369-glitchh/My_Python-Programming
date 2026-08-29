# Create a small program where invalid user input raises a custom exception, 
# logs the error, and continues execution instead of crashing.

import logging


logging.basicConfig(
    level=logging.ERROR,
    format="%(levelname)s: %(message)s"
)

class InvalidInputError(Exception):
    pass

def check_user():
    while True:
        try:
            take_inp = input("Enter user_id: ")
            if take_inp != "admin13":
                raise InvalidInputError("only admin is allowed!")
            
        except InvalidInputError as ive:
            logging.error(ive)

        except Exception as e:
            print(f"{e}")

        else:
            print(f"welcome back! {take_inp}")
            break

check_user()
