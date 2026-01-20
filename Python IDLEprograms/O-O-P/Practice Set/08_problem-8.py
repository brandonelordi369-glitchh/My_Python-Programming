# Create a class ‘Employee’ and add salary and increment properties to it.

class Employee:
    
    @property
    def salary(self):
        return self.sal
    
    @salary.setter
    def salary(self, value):
        self.sal = value
    
    @property
    def increase(self):
        return self.inc
    
    @increase.setter
    def increase(self, value):
        self.inc = value


    def total(self):
        return self.sal + self.inc


a = Employee()


a.salary = 700
a.increase = 50

print(f"The Salary is: {a.salary}$")
print(f"Increment done~ {a.increase}$")

print(f"Total Salary:= {a.total()}$")
