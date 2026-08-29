# Add a static method in problem 2, to greet the user with hello.


class Calculator:
    def __init__(self, n):
        self.n = n
    
    def square(self):
        print(f"The Square of the number '{self.n}' is: {self.n ** 2}")
    
    def cube(self):
        print(f"The Cube of the number '{self.n}' is: {self.n ** 3}")
    
    def squareroot(self):
        print(f"The SquareRoot of the number '{self.n}' is: {self.n * (1 / 2)}")
    
    @staticmethod
    def hello():
        print("Hello there 👋🏼")



a = Calculator(5)
a.hello()
a.square()
a.cube()
a.squareroot()
