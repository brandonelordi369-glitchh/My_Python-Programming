with open("mytext.txt", "r") as f:
    for line in f: # Efficient for large files
        print(line.strip()) # Remove newline characters
