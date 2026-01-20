"""Python allows the else keyword to be used with the 'for' & 'while' loops too.
The 'else' block appears after the body of the loop. The statements in the 'else' 
block will be executed after all the iterations are completed.
The program exits the loop only after the 'else' block is executed."""

# Else with For Loop:-

for i in range(5):
    print(i)
else:
    print("'Sorry no i'")
print("The loop is successfully executed, successfully proccessed & ended. So, now the else statement is executed.")

print('\n')


for i in range(5):
    print(i)
    if i == 4:
        break
else:
    print("'Sorry no i'")
print("The loop was break. So, the else statement is not executed.")

print('\n')


for i in []:
    print(i)
else:
    print("'Sorry no i'")
print("The loop is successfully executed, successfully proccessed & ended. So, now the else statement is executed.")

print('\n')


# Else with While Loop:-

i = 0
while i < 7:
    i += 1
    print(i)
else:
    print("'Sorry no i'")
print("The loop is successfully executed, successfully proccessed & ended. So, now the else statement is executed.")

print('\n')


i = 0
while i < 7:
    i += 1
    print(i)
    if i == 6:
        break
else:
    print("'Sorry no i'")
print("The loop was break. So, the else statement is not executed.")

print('\nI hope U understand this. 😉')
