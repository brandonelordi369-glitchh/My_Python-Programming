class Employee:

    @property
    def name(self):
        return f"{self.fname} {self.lname}"
    
    @name.setter
    def name(self, value):
        self.fname = value.split(" ")[0]
        self.lname = value.split(" ")[1]


a = Employee()

# inp = input("Enter Your Name: ")
# a.name = inp
a.name = "harris Gunn"

print(a.name)
print(f"First Name: {a.fname}")
print(f"Last Name: {a.lname}")
