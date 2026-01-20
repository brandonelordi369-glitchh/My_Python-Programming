marks = [12, 56, 32, 99.5, 12, 45, 1, 4]   # marks out of 100\.
print(marks, "\n")

i = 0
for mrk in marks:
    print(mrk)
    if i == 3:
        print("IMDad, Daddy Cat!")
    i += 1


print('\n', "* Now using enumerate function *: ")


# """This can be written like this using 'Enumerate Function' :- """

for i, mrk in enumerate(marks):
    print(mrk)
    if i == 3:
        print("IMDad, Daddy Cat!")


print('\n')


for i, mrk in enumerate(marks, start=1):
    print(i, mrk, sep=" ~ ")
    if i == 3:
        print("IMDad, Daddy Cat!", end=" = ")



# Byee!~
