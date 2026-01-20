name = "harry"
friend = 'rohan'
c = "\nheheboii"
apple = 'he said, \"I want to eat an apple."'

print("hello " + name)
print("hi " + friend)
print(c)
print("Listen, " + apple)

d = '''\nMathematics is the language of physics. It becomes
easier to describe, understand and apply the physical
principles, if one has a good knowledge of mathematics.
In the present course we shall constantly be using the
techniques of algebra, trigonometry and geometry as
well as vector algebra, differential calculus and
integral calculus. In this chapter we shall discuss the
latter three topics. Errors in measurement and the
concept of significant digits are also introduced.'''
print(d)

x = """\nThe nature around us is colourful and diverse. It
contains phenomena of large varieties. The winds, the
sands, the waters, the planets, the rainbow, heating of
objects on rubbing, the function of a human body, the
energy coming from the sun and the nucleus …… there
are a large number of objects and events taking place
around us."""
print(x)

print("\nhello " + name, '\nhi ' + friend, c, '\nListen, ' + apple)

# '\n' ek escape sequence hai!

'''Indexing👇'''

print(name[0])
print(name[1])
print(name[2])
print(name[3])
print(name[4])
# print(name[5]) # throws an error

# looping through the string👇
for character in name:
    print(character)

for character in apple:
    print(character)
