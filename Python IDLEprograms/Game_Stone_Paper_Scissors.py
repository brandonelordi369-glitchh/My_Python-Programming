'''
Game!!!
'''

import random

# 1 for rock
# 0 for paper 
# -1 for scissor

def game():
    score = 0
    rounds = 0

    y = True
    while y:
        print(rounds)
        computer = random.choice([-1, 0, 1])
        youstr = input("Enter your turn: ")
        youdict = {"r": 1, "p": 0, "s": -1}
        You = youdict[youstr]
        revsdic = {1: "Rock", 0: "Paper", -1: "Scissor"}

        print(f"You chose: {revsdic[You]}\nAlGO chose: {revsdic[computer]}")

        try:
            try:
                if computer == You:
                    return "Its a draw."
                
                else:
                    if computer == 1 and You == -1:
                        score -= 1
                        return "You Lose!"
                    elif computer == -1 and You == 0:
                        score -= 1
                        return "You Lose!"
                    elif computer == 0 and You == 1:
                        score -= 1
                        return "You Lose!"
                    
                    elif computer == -1 and You == 1:
                        score += 1
                        return "You Win!"
                    elif computer == 0 and You == -1:
                        score += 1
                        return "You Win!"
                    elif computer == 1 and You == 0:
                        score += 1
                        return "You Win!"
                    
                    else:
                        "Some error occured |||"
            finally:
                with open("GameScore.txt", "w") as f:
                    f.write(f"Hearts: {score}")
        
        finally:
            # return f"Your score: {score}"
            with open("GameScore.txt", "r") as f:
                hearts = f.read()
                print(hearts)
        
        more = input("Want to play again? [y/n]: ")
        if more == 'n':
            break


play = game()
print(play)
