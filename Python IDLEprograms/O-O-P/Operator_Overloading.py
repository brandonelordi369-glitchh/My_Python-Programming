class Numbers:
    def __init__(self, n):
        self.n = n

    def __add__(self, other):  # 😃
        return self.n - other.n

num1= Numbers(4)
num2 = Numbers(4)

print(num1 + num2)


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"x is {self.x} and y is {self.y}"

    def __add__(self, other):
        return Point(
            self.x + other.x,
            self.y + other.y
        )
    

p1 = Point(1, 4)
p2 = Point(2, 3)
p3 = p1 + p2
print(p3)
