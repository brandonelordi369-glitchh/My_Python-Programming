num = int(input("Enter the number: "))

if num < 0:
    print("Number is negative.")
elif num > 0:
    if num <= 10:
        print("The numer is b/w 1-10")
    elif num >= 10 and num <= 20:
        print("The number is b/w 11-20")
    else:
        print("The number is greater than 20")
else:
    print("Number is zero.")
print("Iam happy.")
