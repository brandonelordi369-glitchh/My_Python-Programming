class Employee:
    company = "DataBricks"

    def __init__(self, name, salary, bond, company = "DataBricks"):
        self.name = name
        self.salary = salary
        self.bond = bond
        self.company = company

    def get_salary(self):
        return self.salary

    def get_info(self):
        print(
            f"The name of the employee is {self.name}.\n"
            f"He currently has contract with {self.company} company for {self.bond} years."
        )


emp1 = Employee("I m dad", 100, 5)
emp1.get_info()
print(emp1.get_salary())

print(Employee.company)
print(f"{emp1.company}\n")

emp2 = Employee("Superman", 101, 8, "BYD")
emp2.get_info()
print(emp2.get_salary())

print(f"{emp2.company}\n")


# 1. type()
#  - Batata hai object kis class ka hai.
print(type(emp2))
print()

# 2. id()
#  - Har object ka ek unique memory address (identity) hota hai.
print(id(emp1))
print(id(emp2))
print()

# 3. isinstance()
#  - Check karta hai object kisi class ka instance hai ya nahi.
print(isinstance(emp2, Employee))
print(isinstance(emp1, Employee))
print()

# 4. dir()
#  - Ye sabse famous introspection function hai.
#  - Ye object ke saare attributes aur methods dikha deta hai.
print(dir(emp1))
print(dir(emp2))
print()

# 5. dict
#  - Ye sirf object ke variables dikhata hai.
print(emp1.__dict__)
print()

# 6. vars()
#  - Ye bhi __dict__ jaisa hi hai.
print(vars(emp2))
print()

# 7. hasattr()
#  - Check karta hai attribute exist karta hai ya nahi.
print(hasattr(emp1, "company"))
print(hasattr(emp2, "company"))
print()

# 8. getattr()
#  - Attribute ki value laata hai.
print(getattr(emp1, "name"))
#  - Default value bhi de sakte ho..
print(getattr(emp1, "age", "Age? Not Found;]"))
print()

# 9. setattr()
#  - Runtime pe naya attribute bana sakte ho.
setattr(emp1, "age", 19)
print(emp1.age)
print(emp1.__dict__)
print()

# 10. delattr()
#  - Attribute delete kar deta hai.
delattr(emp1, "age")

print(emp1.__dict__)

print()

# 11. class dekhna
print(emp1.__class__)
print(emp2.__class__)
print()

# 12. Class ka __dict__
#  - Ye class ke andar kya-kya hai sab dikha deta hai.
print(Employee.__dict__)
print()


"""
~: Bonus Tip :~

Jab bhi tum kisi naye object ya library ko explore kar rahe
hote ho (jaise list, dict, pandas DataFrame, NumPy array, ya apni khud ki class),
dir() aur help() sabse useful introspection tools hote hain.

Ye habit Python developers ko unknown objects ko jaldi samajhne mein bahut help karti hai.
""" 
