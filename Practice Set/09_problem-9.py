# Write a class ‘Complex’ to represent complex numbers, along with overloaded
# operators ‘+’ and ‘*’ which adds and multiplies them.

class ComplexN:
    def __init__(self, r, i):
        self.real = r
        self.imgn = i
    
    def __add__(self, c2):
        return ComplexN(self.real + c2.real, self.imgn + c2.imgn)
    
    # Overload * operator
    def __mul__(self, c2):
        # Formula: (a + bj)(c + dj) = (ac - bd) + (ad + bc)j
        real_part = self.real * c2.real - self.imgn * c2.imgn
        imgn_part = self.real * c2.imgn + self.imgn * c2.real
        return ComplexN(real_part, imgn_part)
    
    def __str__(self):
        sign = '+' if self.imgn >= 0 else '-'
        return f"{self.real} {sign} {abs(self.imgn)}j"



a = ComplexN(1, 4)
b = ComplexN(3, 5)

print(a + b)
print(a * b)
