if (n := len([1, 2, 3, 4, 5])) > 3: 
    print(f"List is too long ({n} elements, expected <= 3)")

print()


def take_data():
    while((data := input("Enter The Value (or type 'q\\' to quit): ")) != "q\\"):
        print(data)
    print("Exiting..")


take_data()
