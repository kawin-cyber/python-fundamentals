
import random

words = ["python", "developer", "hangman", "programming", "computer"]

def choose_word():
    return random.choice(words)

def display_word(word, guessed_letters):
    display = ""
    
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    
    return display

def play_game():
    word = choose_word()
    guessed_letters = []
    attempts = 6
    
    print("\nWelcome to Hangman!")
    
    while attempts > 0:
        print("\nWord:", display_word(word, guessed_letters))
        print("Attempts left:", attempts)
        
        guess = input("Enter a letter: ").lower()
        
        if not guess.isalpha() or len(guess) != 1:
            print("Invalid input! Enter a single letter.")
            continue
        
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue
        
        guessed_letters.append(guess)
        
        if guess in word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            attempts -= 1
        
        if all(letter in guessed_letters for letter in word):
            print("\nYou won!")
            print("The word was:", word)
            return
    
    print("\nYou lost!")
    print("The word was:", word)

def replay():
    choice = input("\nDo you want to play again? (yes/no): ").lower()
    
    if choice == "yes":
        play_game()
        replay()
    else:
        print("Thanks for playing!")


play_game()
replay()

