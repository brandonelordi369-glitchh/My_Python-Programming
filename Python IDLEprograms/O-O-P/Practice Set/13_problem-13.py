# Write a program to print third, fifth and seventh element from a list using enumerate function.

l = [8, 7, 3, 4, 6, 0, 2, 4, 8, 5, 8, 9]


for index, item in enumerate(l):
    if index == 3 or index == 5 or index == 7:
        print(f"The item at index {index} is {item}")
