class Number:
    def __init__(self, n):
        self.n = n

    def __add__(self, num):
        return self.n + num.n
    
    # def __sub__(self, num):
    #     return self.n - num.n
    
    # def __mul__(self, num):
    #     return self.n * num.n
    
    # def __truediv__(self, num):
    #     return self.n / num.n
    
    # def __floordiv__(self, num):
    #     return self.n // num.n
    
    @staticmethod
    def search():
        print("# Search other dunder/magic methods in Python from ChatGPT\\.")


n = Number(1)
m = Number(2)

print(n + m)

# Search other dunder/magic methods in Python from ChatGPT\.
n.search()
