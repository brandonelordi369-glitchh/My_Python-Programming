class Employee:
    company = "Samsung"

    def show(self):
        print(f"The name is {self.name} and company is {self.company}")
    
    # def Changecompany(cls, newname):
    #     cls.company = newname
    
    @classmethod
    def changeCompany(cls, newCompany):
        cls.company = newCompany


x = Employee()
x.name = "Syed Md Imdad"
x.show()
print(Employee.company)
print()

# x.Changecompany("SpaceX")
# x.show()
# print(Employee.company)
# print()

x.changeCompany("Acer")
x.show()
print(Employee.company)
