class Employees:
    def __init__(self, name, occu, incom):
        self.name = name
        self.occupation = occu
        self.income = incom

    def info(self):
        print(f"{self.name} is {self.occupation}. (Income is ~ {self.income})")


a = Employees("Imdad", "an ML Engineer", "20 LPA")
b = Employees("Anonymous", "a Data Scientist", "20 LPA")

a.info()
b.info()


print('\n')

# try:
#     c = Employees("The WillPower Star", "a Documentary Creator", "OMG", "& he's very good.")
#     c.info()
# except Exception as e:
#     print(e)                  

# # O/P ==:>   Employees.__init__() takes 4 positional arguments but 5 were given.
