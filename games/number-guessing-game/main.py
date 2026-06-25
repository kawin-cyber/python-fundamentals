import random

def show_rules():
    print("\n--- Game Rules ---")
    print("1. You will set the number range (e.g., 1 to 50).")
    print("2. The computer will randomly choose a number in that range.")
    print("3. You must guess the number within the allowed attempts.")
    print("4. After each guess, you'll be told if it's too high or too low.")
    print("5. If you guess correctly or run out of attempts, the game ends.")
    print("6. You can choose to continue or quit after each round.\n")

def play_game():
    try:
        lower = int(input("Enter the lower bound of the range: "))
        upper = int(input("Enter the upper bound of the range: "))
    except ValueError:
        print("Invalid input! Please enter numbers only.")
        return

    if lower >= upper:
        print("Invalid range! Upper bound must be greater than lower bound.")
        return

    secret_number = random.randint(lower, upper)

    max_attempts = (upper - lower).bit_length()
    print("You have", max_attempts, "attempts to guess the number between", lower, "and", upper)

    attempts = 0
    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                print("Correct! The number was", secret_number, ". You guessed it in", attempts, "attempts.")
                break
        except ValueError:
            print("Invalid input! Please enter a number.")

    else:
        print("Out of attempts! The number was", secret_number)

def main():
    show_rules()
    while True:
        play_game()
        choice = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if choice != "yes":
            print("Thanks for playing! Goodbye")
            break

main()
