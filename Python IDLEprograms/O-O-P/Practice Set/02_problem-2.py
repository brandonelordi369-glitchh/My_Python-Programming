# Write a class “Calculator” capable of finding square, cube and square root of a number.


class Calculator:
    def __init__(self, n):
        self.n = n
    
    def square(self):
        print(f"The Square of the number '{self.n}' is: {self.n ** 2}")
    
    def cube(self):
        print(f"The Cube of the number '{self.n}' is: {self.n ** 3}")
    
    def squareroot(self):
        print(f"The SquareRoot of the number '{self.n}' is: {self.n * (1 / 2)}")



a = Calculator(5)
a.square()
a.cube()
a.squareroot()
