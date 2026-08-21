class Circle:
    def area(self):
        print("pi * (radius ** 2)")

class Triangle:
    def area(self):
        print("(1/2) * base * height")

class Rectangle:
    def area(self):
        print("length * breadth")


shapes = [Circle(), Triangle(), Rectangle()]
for shape in shapes:
    shape.area()

print()


class Dog:
    def speak(self):
        print("Wouuf!")

class Robot:
    def speak(self):
        print("Hello! I am a robot")


def make_speak(obj):
    obj.speak()


make_speak(Robot())
make_speak(Dog())
