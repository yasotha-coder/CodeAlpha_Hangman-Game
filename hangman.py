import random

# List of predefined words
words = ["python", "apple", "computer", "orange", "school"]

# Randomly choose a word
word = random.choice(words)

# Create blanks for the guessed word
guessed = ["_"] * len(word)

# Store guessed letters
guessed_letters = []

# Maximum wrong guesses
wrong_guesses = 0
max_wrong = 6

print("===== HANGMAN GAME =====")

while wrong_guesses < max_wrong and "_" in guessed:
    print("\nWord:", " ".join(guessed))
    print("Wrong guesses left:", max_wrong - wrong_guesses)

    letter = input("Enter a letter: ").lower()

    # Check if already guessed
    if letter in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(letter)

    # Check if letter is in the word
    if letter in word:
        for i in range(len(word)):
            if word[i] == letter:
                guessed[i] = letter
        print("Correct!")
    else:
        wrong_guesses += 1
        print("Wrong!")

# Result
if "_" not in guessed:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over!")
    print("The correct word was:", word)
