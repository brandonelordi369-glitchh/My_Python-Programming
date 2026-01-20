"""
The finally code block is also a part of exception handling.
When we handle exception using try & except block, we can include a finally 
block at the end. The finally block is always executed, so it is generally 
used for doing the concluding tasks like closing database connection or may 
be ending the program execution with a delightful message.
One of the important us cases of finally block is in a function which returns a value.
"""


# btw Note that function ka to ek rule tha ki agar tum return ho jaoge to uske aage kuch execute nhi hoga.


def final():
    try:
        l = [1, 2, 4, 6]
        k = int(input("Enter the index: "))
        print(l[k])
        return 1
    except:
        print("Some error occurred")
        return 0
    finally:
        print("I am always executed.")


x = final()
print(x)
