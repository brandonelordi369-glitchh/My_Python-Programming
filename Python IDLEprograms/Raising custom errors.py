# Raising custom errors :-
"""Sometimes we may need to create our own custom exceptions that serve our purpose.
In python, we can raise custom errors by using the 'raise' keyword."""


# take_input = int(input("Enter number b/w 5 to 15: "))

# if take_input < 5 or take_input > 15:
#     raise ValueError("***Please input values between 5 to 15!***")



# def get_input():
#     while True:
#         user_input = input("Enter a number between 5 and 9 (or type 'quit' to exit): ")
        
#         if user_input == "quit":
#             print("Exiting the program.")
#             return
        
#         try:
#             take_input = int(user_input)
#             if take_input < 5 or take_input > 9:
#                 raise ValueError("***Please input values between 5 and 9!***")
#             return take_input  # Valid input
#         except ValueError as ve:
#             print(ve)

# # Call the function
# user_value = get_input()
# if user_value:
#     print(f"You entered: {user_value}")



def get_input():
    user_input = input("Enter a number between 5 and 9 (or type 'quit' to exit): ")
    
    if user_input == "quit":
        print("Exiting the program.")
        return
    else:
        try:
            take_input = int(user_input)
            if take_input < 5 or take_input > 9:
                raise ValueError("***Please input values between 5 and 9!***")
            return take_input
        except ValueError as ve:
            raise ve

# Call the function
try:
    user_value = get_input()
    if user_value:
        print(f"You entered: {user_value}")
except ValueError as e:
    print(e)
