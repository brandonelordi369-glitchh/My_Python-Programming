"""Exception handling is the process of responding to unwanted or unexpected 
events when a computer program runs. Exception handling deals with these 
events to avoid the program or system crashing. And without this process, 
execptions would disrupt the normal operations of programs."""

# a = int(input("Enter a no. : "))
# print(f"Multiplication table for {a} till 10 is :-")

# for i in range(1, 11):
#     print(f"{a} x {i} = {a * i}")

# print('\n')


# Python try...except :-
"""
try...except blocks are used in pyhton to handle errors & exceptions.
The code in try block runs when there is no error. If the try block catches 
error, then the except block is executed.
"""

uid = (input("Enter userid: "))
try:
    uid = int(uid)
    print("Welcome ", uid, "🖐️")
    print("What's the point?")
except:
    print("Invalid userid!")

print("\n{Some important lines of code.}")
print("end of program.")

print('\n')


# Specific tarah ka exception handle kr skte ho:-
try:
    a = [6, 13, 8]
    print(a)
    num = int(input("enter an integer: "))
    print(a[num])
except ValueError:
    print("invalid input! please enter an integer.")
except IndexError:
    print("index error!")

print("\n{Some important lines of code.}")
print("end of program.")

print('\n')
