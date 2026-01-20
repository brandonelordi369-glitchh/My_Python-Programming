"""
write a python program to translate a msg into secret code language.
Use the rules below to translate norman English into SCLanguage.

* For encoding *
1) If the word contains atleast 3 characters, remove the first letter and append it at the end.
2) Now append three random characters at the starting and the end.
3) else, simply reverse the string

* For decoding *
1) If the word contains less than three characters, simply reverse it.
2) else, remove 3 random characters from start & end,
  Now remove the last letter & append it to the beginning.

~~ Your program should ask whether you want to code or decode ~~
"""



# Solution:-


def encode():
    lwod = []
    n = input("Enter your msg (String): ")
    if len(n) < 3:
        print(n[::-1])
    else:
        nword = n.split(" ")
        for i in nword:
            r1 = "ue&"
            r2 = "3$%"
            snew = r1 + i[1:] + i[0] + r2
            lwod.append(snew)
        print(" ".join(lwod))


def decode():
    lwod =[]
    n = input("Enter your msg (String): ")
    if len(n) < 3:
        print(n[::-1])
    else:
        nword = n.split(" ")
        for i in nword:
            snew = i[3:-3]
            snew = snew[-1] + snew[:-1]
            lwod.append(snew)
        print(" ".join(lwod))


decode()
