# Write a program that reads a file and creates another file with all words converted to uppercase.

import os 


with open("mytext.txt", 'r') as file:
    content = file.read().upper()

with open("mytext_upper.txt", 'w+') as file:
    file.write(content)

    file.seek(0)
    print(file.read())
