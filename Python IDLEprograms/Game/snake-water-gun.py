import random

def get_computer_choice():
    """Generate a random choice for the computer."""
    choices = ["snake", "water", "gun"]
    return random.choice(choices)

def get_user_choice():
    """Get user's choice with validation."""
    valid_choices = ["snake", "water", "gun"]
    while True:
        user_choice = input("Enter your choice (snake/water/gun): ").lower()
        if user_choice in valid_choices:
            return user_choice
        else:
            print("Invalid choice! Please choose snake, water, or gun.")

def determine_winner(user_choice, computer_choice):
    """Determine the winner based on game rules.
    
    Rules:
    - Gun beats Snake
    - Water beats Gun
    - Snake beats Water
    """
    if user_choice == computer_choice:
        return "It's a tie!"
    
    if (user_choice == "gun" and computer_choice == "snake") or \
       (user_choice == "water" and computer_choice == "gun") or \
       (user_choice == "snake" and computer_choice == "water"):
        return "You win!"
    else:
        return "Computer wins!"

def display_result(user_choice, computer_choice, result):
    """Display game result with choices."""
    print(f"\nYour choice: {user_choice}")
    print(f"Computer's choice: {computer_choice}")
    print(result)

def play_game():
    """Main game function."""
    user_score = 0
    computer_score = 0
    rounds = 0
    
    print("\n===== SNAKE WATER GUN GAME =====")
    print("Rules:")
    print("- Gun beats Snake")
    print("- Water beats Gun")
    print("- Snake beats Water")
    
    while True:
        print(f"\nRound {rounds + 1}")
        print(f"Score - You: {user_score}, Computer: {computer_score}")
        
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()
        result = determine_winner(user_choice, computer_choice)
        display_result(user_choice, computer_choice, result)
        
        if "You win" in result:
            user_score += 1
        elif "Computer wins" in result:
            computer_score += 1
        
        rounds += 1
        
        play_again = input("\nPlay another round? (y/n): ").lower()
        if play_again != "y":
            break
    
    print("\n===== GAME OVER =====")
    print(f"Final Score - You: {user_score}, Computer: {computer_score}")
    
    if user_score > computer_score:
        print("Congratulations! You won the game!")
    elif computer_score > user_score:
        print("Computer wins the game! Better luck next time!")
    else:
        print("The game ended in a tie!")

# Start the game
if __name__ == "__main__":
    play_game()
