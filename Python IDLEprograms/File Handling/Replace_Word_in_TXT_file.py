content = """Donkey is a nice Donkey but not a bad Donkey. ganda
Bhai aap bahut hi ganda ho. Donkey is good.
hadoop"""

words = ["Donkey", "bad", "ganda"]


with open("replace_file.txt", 'w+') as f:
    # Write the modified content
    f.write(content)
    
    # To read after writing, seek back to the beginning
    f.seek(0)

    # Now read and print
    content = f.read()
    print(f"{content}\n")

for i in words:
    content = content.replace(i, "^" * len(i))

with open("replace_file.txt", "w+") as f:
    f.write(content)

    f.seek(0)
    
    result = f.read()
    print(result)
