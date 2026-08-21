# good for encapsulation.
# for more info see CWH's video on this.

class Employee:
    name = "Clarke"

    # def __len__(self, name):
    #     len(name)

    def __len__(self, name):
        i = 0
        for i in name:
            i += 1
        return i

e = Employee()
print(e.name)
print(len(e.name))


class Person:
    def __init__(self, name, age):
        self.name = name 
        self.age = age

    def __str__(self):  # User-friendly representation..
        return f"The name is {self.name} and the age is {self.age}."

    def __repr__(self):  # Developer/debug friendly representation..
        return f"name: {self.name}\nage: {self.age}"

p1 = Person("Brandon Pierre", 20)
print(p1)
print()
print(str(p1))
print()
print(repr(p1))

print()
'''
Ek important point

__repr__() ka purpose sirf print(repr(obj)) nahi hai.

For example, agar tum list mein object rakho:

    people = [p1]
    print(people)

Python list ke andar objects ko generally repr() form mein display karta hai.

Isliye __repr__() ka proper implementation debugging ke liye kaafi useful hota hai.
'''

people = [p1]
print(people)
