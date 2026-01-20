class Employee:
    a = 1
    
    @classmethod
    def show(cls):
        print(f"The class attribute of a is {cls.a}")
    
    # def show(self):  # Try this by commenting out the above.
    #     print(f"The class attribute of a is {self.a}")


e = Employee()
e.a = 45

e.show()
