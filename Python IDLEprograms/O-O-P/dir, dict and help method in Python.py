# dic :~

x = [1, 2, 3]  # Can be done with a Tuple as well.
print(dir(x))
print(x.__add__)
# print(x.__adddd__)  # Error dega bro.


# __dict__ :~

class Person:
    def __init__(self, name , age):
        self.Name = name
        self.Age = age
        self.Version = 1

p = Person("John", 25)
print(p.Name)
print(p.Age)
print(p.Version)

print(p.__dict__)


# help :~

# print(help(str))
# print(help(Person))
