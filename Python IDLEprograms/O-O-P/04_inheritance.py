class Manager:
    manager = "Rob Bernolds"
    def tellmangr(self):
        print(f"The Manager of the company is '{self.manager}'")

class Mnc:
    mnc = "Hel9"
    def tellmnc(self):
        print(f"The Mnc '{self.mnc}' is in Berlin.")

class Work:
    hours = 7
    def tellwork(self):
        print(f"The Work-hour is {self.hours}hrs.")


class ProCodemer(Manager, Mnc, Work):  # This is a Multiple inhericance.
    def __init__(self, name, prfs, sal):
        self.name = name
        self.prfs =prfs
        self.sal = sal
    
    def describe(self):
        print(f"'{self.name}' is '{self.prfs}' and his salary is approx. {self.sal}$.")


a = ProCodemer("Imdad", "an Ai Engineer", 700)
a.describe();a.tellmnc();a.tellmangr();a.tellwork()  # A new way found 🙂.
