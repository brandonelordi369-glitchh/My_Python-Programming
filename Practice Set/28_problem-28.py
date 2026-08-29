# Use the walrus operator to read input until the user enters "quit". Print each input as it is entered.

def take_data():
    while((text := input("Enter Text (or type 'q\\' to quit): ")) != "q\\"):
        print(text)
    print("Exiting..")


take_data()
