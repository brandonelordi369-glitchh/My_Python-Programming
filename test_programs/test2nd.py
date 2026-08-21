# # ip =  input('enter a string: ')
# ip = "No, that syntax won't work! In Python's match/case statements, you can't use or in patterns. Instead, you need to use the | operator to match multiple values:"

# s = 0
# sp = ip.split()
# for i in sp:
#     for p in i:
#         # print(p)
#         match p:
#             case "a" | "A":
#                 s += 1
#             case "e" | "E":
#                 s += 1
#             case "i" | "I":
#                 s += 1
#             case "o" | "O":
#                 s += 1
#             case "u" | "U":
#                 s += 1
#             case _:
#                 pass

# print(s)


# # More convienient & pythonic way to do this: https://claude.ai/share/4e09815d-5345-493e-9996-fd358bbe26f3 ;
# # ip = input('enter a string: ')
# s = sum(1 for p in ip if p.lower() in "aeiou")
# print(s)


# # ques 2nd: to check whether a string is palindrome 
# st = "orry"
# if (st == st[::-1]):
#     print("yes")
# else:
#     print("no")

# def fib(n):
#     if n == 0 or n == 1:
#         return n
    
#     a, b = 0, 1
#     for _ in range(2, n + 1):
#         a, b = b, a + b
#     return b

# n = fib(100)
# print(n)


# def sum_of_digits(n):
#     if n == 0:
#         return 0
#     return sum_of_digits(n-1) + n

# print(sum_of_digits(10))


# 1. Remove duplicates from a list using a set
def remove_duplicates(numbers):
    """Remove duplicates from a list and return as a list."""
    return list(set(numbers))

# Example usage
numbers = [1, 2, 3, 2, 4, 1, 5, 3, 6]
unique_numbers = remove_duplicates(numbers)
print("Original list:", numbers)
print("Without duplicates:", unique_numbers)
print()


# 2. Find the product with the highest price
def find_highest_priced_product(products):
    """Find the product with the highest price in a dictionary."""
    if not products:
        return None
    return max(products, key=products.get)

# Example usage
products = {
    "Apple"  : 1.50,
    "Banana" : 0.75,
    "Orange" : 2.00,
    "Mango"  : 3.50,
    "Grapes" : 2.25
}
highest_product = find_highest_priced_product(products)
print("Products and prices:", products)
print(f"Highest priced product: {highest_product} (${products[highest_product]})")
print()


# 3. Merge two dictionaries into one
def merge_dictionaries(dict1, dict2):
    """Merge two dictionaries. If keys overlap, dict2 values override dict1."""
    merged = dict1.copy()
    merged.update(dict2)
    return merged

# Alternative using dictionary unpacking (Python 3.5+)
def merge_dictionaries_alt(dict1, dict2):
    """Merge two dictionaries using unpacking operator."""
    return {**dict1, **dict2}

# Example usage
dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"c": 4, "d": 5, "e": 6}
merged = merge_dictionaries(dict1, dict2)
print("Dictionary 1:", dict1)
print("Dictionary 2:", dict2)
print("Merged dictionary:", merged)
print("Note: 'c' was in both, so dict2's value (4) was kept")
