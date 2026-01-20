"""
A class is a blueprint or a template for creating objects, providing initial values for state (member variables or attributes),
 and implementations of behavior (member functions or methods). The user-defined objects are created using the class keyword.
"""

# * Creating a Class :
class Employees:
    name = ""
    occupation = ""
    income = ""

    def info(self):
        '''Self means that object on which the method is being called.'''
        print(f"{self.name} is {self.occupation}. (Income is ~ {self.income})")



# * Creating an Object :
# '''Object is the instance of the class used to access the properties of the class Now lets create an object of the class.'''

a = Employees()
b = Employees()

a.name = "Imdad"
a.occupation = "an ML Engineer"
a.income = "20 LPA"

b.name = "Nitika"
b.occupation = "a Data Scientist"
b.income = "20 LPA"


a.info()
b.info()


c = Employees()
c.info()  # It will take defalut values from the object.


# if def info() wasn't there then :-
# print(a.name, a.occupation)



# * SELF PARAMETER * :-
'''The self parameter is a reference to the current instance of the class, and is used to access variables that
 belongs to the class. It must be provided as the extra parameter inside the method definition.'''
