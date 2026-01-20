# Store the multiplication tables generated in problem 3 in a file named Tables.txt.

n = int(input("Enter a number: "))
mlt = [n * i for i in range(1, 11)]

with open('Tables.txt', 'a+') as f:
    f.write(f"Table of {n}: {str(mlt)} \n")
    f.seek(0)
    print(f.read())
