import random

def roll_dice():
    return random.randint(1, 6)

def show_result(player, computer):
    print(f"\nYou rolled: {player}")
    print(f"Computer rolled: {computer}")
    
    if player > computer:
        print("You win this round!")
        return "player"
    elif player < computer:
        print("Computer wins this round!")
        return "computer"
    else:
        print("It's a tie!")
        return "tie"

def play_game():
    player_score = 0
    computer_score = 0
    
    rounds = int(input("Enter number of rounds: "))
    
    for i in range(1, rounds + 1):
        print(f"\n--- Round {i} ---")
        
        input("Press Enter to roll the dice...")
        
        player_roll = roll_dice()
        computer_roll = roll_dice()
        
        winner = show_result(player_roll, computer_roll)
        
        if winner == "player":
            player_score += 1
        elif winner == "computer":
            computer_score += 1
    
    print("\n===== FINAL SCORE =====")
    print(f"You: {player_score}")
    print(f"Computer: {computer_score}")
    
    if player_score > computer_score:
        print("You won the game!")
    elif player_score < computer_score:
        print("Computer won the game!")
    else:
        print("It's a draw!")


def replay():
    choice = input("\nPlay again? (yes/no): ").lower()
    
    if choice == "yes":
        play_game()
        replay()
    else:
        print("Game Over.")


play_game()
replay()
