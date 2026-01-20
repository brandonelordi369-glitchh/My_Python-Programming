# We are going to write a program that generates a random number and asks the user to
# guess it.
# If the player’s guess is higher than the actual number, the program displays 
# “Lower number please”. Similarly, if the user’s guess is too low, the program prints
# “higher number please”. When the user guesses the correct number, the program displays 
# the number of guesses the player used to arrive at the number.


import random

c = random.randint(1, 100)

guesses = 1
g = -1
while g != c:
    g = int(input("Guess a number b/w 1 to 100: "))

    if g == c:
        print("You Guessed it Correct.")
    elif g > c:
        print("Lower number please`")
    elif g < c:
        print("Higher number please`")
    guesses += 1


print(f"You have guessed the number {c} correctly in {guesses} attempts.")
