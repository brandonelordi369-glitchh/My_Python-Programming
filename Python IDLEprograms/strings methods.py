# Strings are immutable.
a = "Harry"
print(len(a))

# upper():
print(a.upper())

# lower():
print(a.lower())

print(a)

b = "!!!Harry!!!!!"
# rstrip():
print(b.rstrip("!"))  # **********

# replace():
print(b.replace("Harry", "John"))

# split():
c = "!!Harry!!! !!!!!!!! Hehehehe ^^^^ Harry"
print(c.split(" "))

# capitalize():
d = "intRoduCtioN tO jS."  # sirf sentence/line ke pehle letter/alphabet ko hi capitalise krega aur baaki sab ko small letter me bana dega.
print(d.capitalize())

# center():
e = "Welcome to the Console!!!"
print(e)
print(e.center(50))
print(len(e))
print(len(e.center(50)))

# count:
print(c.count("Harry"))

# endswith:                    "ye case-sensitive ha"
print(c.endswith("!"))
print(c.endswith("y"))
print(c.endswith("!", 4, 10))

# find:
xf = "He's name is Dan. He is an honest man."
print(xf.find("is"))  # 'find()' "is" ki Ist occurence ki index find krega
print(xf.find("the"))  # agar falana word nhi ha given string mein toh '-1' return krega.

# index():            # same as 'find()'. Ye tabhi use krte ha jab ham absolutely sure hotein hai ki falana word given string mein ha.
print(xf.index("is"))
# print(xf.index("the"))  # agar falana word nhi ha given string mein toh ERROR return krega.

kp = "HELLO Guys"
ks = "HELLOGuys"
zn = "AHFhd23841"
fj = "DhDUG84984@!&%&^***"

# isalnum():
print(kp.isalnum())
print(ks.isalnum())
print(zn.isalnum())
print(fj.isalnum())

# isalpha():
print(kp.isalpha())
print(ks.isalpha())
print(zn.isalpha())
print(fj.isalpha())

# islower():
print(ks.islower())

fk = "jfjhkjjf3443#$%#$"
gx = "hey guys"
ht = "heyguys"

print(fk.islower())
print(gx.islower())
print(ht.islower())

# isprintable():
print(ht.isprintable())

hv = "Hey \nguys"
print(hv.isprintable())

# isspace():
qx = "                 "     # using spacebar
qz = "                 "     # using tab

print(qx.isspace())
print(qz.isspace())

# istitle():
l1 = "World Health Organisation"
l2 = "World health organisation"

print(l1.istitle())
print(l2.istitle())

# isupper():
print(l2.isupper())
print(l1.isupper())
l3 = "WORLD BREAKER HULK"
print(l3.isupper())

# startswith():                  "ye case-sensitive ha"
print(l3.startswith("WORLD"))
print(l3.startswith("World"))

# swapcase():                    "ye uppercase ko lower aur lowercase ko uppercase mein swap kr deta hai."
print(l1.swapcase())

# title():
print(l2.title())
