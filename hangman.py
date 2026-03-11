import random

# Predefined list of words
words = ["python", "hangman", "program", "simple", "intern"]

# Randomly choose a secret word
secret_word = random.choice(words)

# Initialize variables
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

# Colors
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"

# Welcome message
print(f"{CYAN}==============================")
print("      🎮 Welcome to HANGMAN 🎮")
print("==============================")
print("Guess the secret word one letter at a time!")
print(f"You have {max_wrong} chances. Good luck! 🍀")
print("==============================", RESET)

# Display blank word
print("\nWord: " + "_ " * len(secret_word))

# Main game loop
while wrong_guesses < max_wrong:
    guess = input(f"\n🔠 Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print(f"{YELLOW}⚠  Please enter a single alphabet letter.{RESET}")
        continue

    if guess in guessed_letters:
        print(f"{YELLOW}⚠  You already guessed '{guess}'. Try another letter!{RESET}")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in secret_word:
        print(f"{GREEN}✅ Good guess! '{guess}' is in the word.{RESET}")
    else:
        wrong_guesses += 1
        print(f"{RED}❌ Wrong guess! You have {max_wrong - wrong_guesses} chances left.{RESET}")

    # ✏ Display current progress
    current_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            current_word += f"{letter} "
        else:
            current_word += "_ "
    print("\n🧩 Word: " + current_word.strip())

    # Check win condition
    if all(letter in guessed_letters for letter in secret_word):
        print(f"\n{GREEN}🎉 Congratulations! You guessed the word: {secret_word.upper()} 🏆{RESET}")
        break

# If player loses
if wrong_guesses == max_wrong:
    print(f"\n{RED}😞 Game Over! You ran out of chances.")
    print(f"The correct word was: {secret_word.upper()}{RESET}")
    print("Better luck next time! 💪")

