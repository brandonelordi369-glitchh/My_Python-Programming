class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    
    @classmethod
    def fromStr(cls, string):  # By doing this, we have simplied our code.
        name = string.split(", ")[0]
        salary = int(string.split(", ")[1])
        return cls(name, salary)
    
    @classmethod
    def fromData(cls, stn):
        name = stn.split("-")[0]
        salary = int(stn.split("-")[1])
        return cls(name, salary)


a = Employee("Harry", 100000)
print(f"{a.name}\n{a.salary}")

string = "John, 90000"
e = Employee.fromStr(string)
print(f"Name: '{e.name}', Salary: {e.salary}")

data = "Imdad-20000"
f = Employee.fromData(data)
print(f"Name: '{f.name}', Salary: {f.salary}")
