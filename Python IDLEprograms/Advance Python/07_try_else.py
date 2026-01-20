# Sometimes we want to run a piece of code when try was successful.

try:
    a = int(input("Hey, Enter a number: "))
    print(a)

    
except Exception as e:
    print(e) 


else:
    print("I am inside else")
    # This will run only when 'try'-block runs successfully _without error.
