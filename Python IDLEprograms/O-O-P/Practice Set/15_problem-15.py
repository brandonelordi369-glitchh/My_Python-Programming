# Write a program to display a/b where a and b are integers. If b=0, display infinite
# by handling the ‘ZeroDivisionError’.

a = int(input("Enter ist number: "))
n = int(input("Enter 2nd number: "))

try:
    print(a/n)
except ZeroDivisionError as z:
    print("Infinite!\\.")
