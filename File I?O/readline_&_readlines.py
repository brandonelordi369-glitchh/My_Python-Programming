with open("mytext.txt", "r") as file:
    content = file.readline()  # Reads one line.
    print(content)
    # ab pointer ek line niche se read karega..
    content2 = file.readlines()  # Reads all lines and returns them as a list.
    print(content2)
