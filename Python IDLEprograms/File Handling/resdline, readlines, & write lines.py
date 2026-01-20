# ~~~Writing in the file.~~~

"""* Ist Method *"""
# f = open("datasets.txt", "w")
# l = ["56, 45, 67", "12, 34, 63", "13, 64, 23"]
# for i in l:
#     f.write(i + '\n')
# f.close()


"""* 2nd Method *"""
# f = open("datasets.txt", "w")
# l = ["56, 45, 67\n", "12, 34, 63\n", "13, 64, 23\n"]
# f.writelines(l)
# f.close()



# ~~~Reading from the file.~~~

# """* Ist Method *"""
print('* Reading through Ist method * :-\n')

with open("datasets.txt", "r") as f:
    i = 0
    while True:
        i += 1
        line = f.readline()
        if not line:
            break

        m1 = int(line.split(',')[0])
        m2 = int(line.split(',')[1])
        m3 = int(line.split(',')[2])

        print(f"The marks of student {i} in Maths is {m1}")
        print(f"The marks of student {i} in English is {m2}")
        print(f"The marks of student {i} in SSt is {m3}")
        print('\n')


# """* 2nd Method *"""
print('* Reading through 2nd method * :-\n')

with open("datasets.txt", "r") as f:
    for i, line in enumerate(f, start=1):
        line = line.strip()  # removes newline and any trailing spaces

        # m1, m2, m3 = map(int, line.strip().split(','))
        m1 = int(line.split(',')[0])
        m2 = int(line.split(',')[1])
        m3 = int(line.split(',')[2])

        print(f"The marks of student {i} in Maths is {m1}")
        print(f"The marks of student {i} in English is {m2}")
        print(f"The marks of student {i} in SSt is {m3}")
        print()



'''
Question: I want to know that how can it prints the lines from datasets.txt without read() or readline() function?

Answer:
for line in f: is not magic — it's shorthand!
Python automatically reads the file line by line when you do: "for i, line in enumerate(f, start=1):"
Under the hood, this uses the file object's iterator protocol, which is optimized to:

    Read one line at a time

    Use less memory (efficient for big files)

    Avoid loading the entire file at once (unlike f.read())

So yes — even though you don't explicitly call .read() or .readline(), the for loop implicitly does it behind the scenes.


more info at: https://chatgpt.com/share/67f6088b-1f30-8001-879d-2155cbaa709f
    https://chatgpt.com/share/67f61dfa-ad34-8001-83bc-2d6f9ad54589
'''
