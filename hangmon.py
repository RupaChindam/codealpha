import random

# List of predefined words
words = ["python", "apple", "computer", "coding", "laptop"]

# Randomly choose a word
secret_word = random.choice(words)

# Variables
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("🎮 Welcome to Hangman Game!")
print("Guess the word one letter at a time.")

# Game loop
while wrong_guesses < max_wrong_guesses:

    # Display current progress
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if word is completed
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", secret_word)
        break

    # User input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠ Please enter only one alphabet letter.")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("⚠ You already guessed that letter.")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Correct or wrong guess
    if guess in secret_word:
        print("✅ Correct guess!")
    else:
        wrong_guesses += 1
        remaining = max_wrong_guesses - wrong_guesses
        print("❌ Wrong guess!")
        print("Remaining attempts:", remaining)

# If player loses
if wrong_guesses == max_wrong_guesses:
    print("\n💀 Game Over!")
    print("The correct word was:", secret_word)