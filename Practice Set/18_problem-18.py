# Write a program to filter a list of numbers which are divisible by 5.

l = [3, 4, 6, 5, 1, 9, 7, 2, 3, 90, 178]

def divi5ibl(n):
    if n % 5 == 0:
        return True
    return False


div_5 = filter(divi5ibl, l)
print(list(div_5))

pass
