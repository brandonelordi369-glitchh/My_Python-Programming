# Create a class “Programmer” for storing information of few programmers working at Microsoft.


class Programmer:
    company = "Microsoft"
    def __init__(self, name, desig, sal):
        self.name = name
        self.desig = desig
        self.sal = sal
    
    def getInfo(self):
        print(f"Name: {self.name}\nDesignation: {self.desig}\nCompany: {self.company}\nSalary: {self.sal}\n")


marsden = Programmer("Marsden", "Web-Dev", 140000)
imdad = Programmer("Imdad", "Py-Dev", 40000)
harris = Programmer("Harris", "App-Dev", 150000)
charles = Programmer("Charles", "Debugger", 110000)
michael = Programmer("Michael", "IT-Admin", 100000)

marsden.getInfo()
imdad.getInfo()
harris.getInfo()
charles.getInfo()
michael.getInfo()
