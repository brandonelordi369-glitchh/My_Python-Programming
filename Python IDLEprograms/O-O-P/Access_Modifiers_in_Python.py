# private access specifiers:-

class Employee:
    def __init__(self):
        self.__name = "Harris"

a = Employee()

# print(a.name)  # Can't be accessed directly.

print(a._Employee__name)  # Can be accessed indirectly through Name Mangling.

print(a.__dir__())

print()


# protected access specifiers:-

class Student:
    def __init__(self):
        self._name = "Ken"

    def _funName(self):      # protected method
        return "CodeWithKen"

class Subject(Student):       #inherited class
    pass

obj = Student()
obj1 = Subject()
print(dir(obj))

# calling by object of Student class
print(obj._name)      
print(obj._funName())     
# calling by object of Subject class
print(obj1._name)    
print(obj1._funName())
