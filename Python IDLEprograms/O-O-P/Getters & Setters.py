class MyClass:
    def __init__(self, value):
        self._value = value

    @property
    def value(self):
        return self._value

    def get_value(self):
        return self.value

obj = MyClass(10)
print(obj.value)
print(obj.get_value())


class Employee:
    def __init__(self, name, salary):
        self.name = name 
        self.salary = salary

    @property
    def last_name(self):
        return f"Last Name is {self.name.split(" ")[1]}."

    @last_name.setter
    def last_name(self, new_name):
        self.name = f"{self.name.split(" ")[0]} {new_name}"



e1 = Employee("Brandon Elordi", 200)
print(e1.last_name)
e1.last_name = "Marsden"
print(e1.last_name)
