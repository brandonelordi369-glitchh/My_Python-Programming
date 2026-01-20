# first try in file handling !!

"""Writing in a text (.txt) file"""
# f = open('mytext.txt', 'w')
# f.write("Ist attempt in file handling in whole clas12 year.\n")
# f.close()

"""Reading a text file"""
f = open('mytext.txt')
c = f.read()
print(c)

"""Appending in a .txt file"""
# f = open('mytext.txt', 'a')
# f.write("hlo.\n")
# f.close()

# f = open('mytext.txt')
# c = f.read()
# print(c)


"""Opening in binary mode"""
f = open('mytext.txt', 'rb')
c = f.read()
print(c)
