#Clears terminals
import os
os.system('cls' if os.name == 'nt' else 'clear')

import random

print("Welcome to Sami's hangman game!")

# Word lists
easy = ("alarm", "flood", "sugar", "lunch", "shine", "throw", "coach", "entry", "water", "feast")
medium = ("impress", "elegant", "steward", "edition", "student", "looting", "vehicle", "soldier", "retired", "include")
hard = ("precedent", "undertake", "permanent", "chemistry", "coalition", "parameter", "recognize", "waterfall", "talkative", "intention")
samig = ("syphers", "jazz", "rhythms", "uncopyrightable", "phlegm", "proxy", "lynx", "xylophone", "oats", "silhouette")

# Ask the user to select difficulty until valid
while True:
    difficulty = input("Select your difficulty (easy/medium/hard/samig): ").lower()
    if difficulty == "easy":
        word = random.choice(easy)
        break
    elif difficulty == "medium":
        word = random.choice(medium)
        break
    elif difficulty == "hard":
        word = random.choice(hard)
        break
    elif difficulty == "samig":
        word = random.choice(samig)
        break
    else:
        print("Invalid choice. Please select: easy, medium, hard, or samig.\n")

print(f"\nWord selected! It has {len(word)} letters.\n")

# Hangman frames
hangman = (
"""  +---+
  |   |
      |
      |
      |
      |
=========""", 
"""  +---+
  |   |
  O   |
      |
      |
      |
=========""", 
"""  +---+
  |   |
  O   |
  |   |
      |
      |
=========""", 
"""  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""", 
"""  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""", 
"""  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""", 
"""  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
========="""
)

# Game state
wrong = 0
max_wrong = len(hangman) - 1   # last index is final full hangman
used = []                      # shows what words have been used so far
blanks = ["_"] * len(word)     # use list so we can update positions easily

# Main game loop
while wrong < max_wrong and "".join(blanks) != word:
    print(hangman[wrong])
    print("Word so far: " + " ".join(blanks))
    print("Letters used: " + ", ".join(used) if used else "Letters used: None")
    guess = input("Pick a letter: ").lower().strip()

    if not guess.isalpha() or len(guess) != 1:
        print("Please enter a single letter.\n")
        continue

    if guess in used:
        print("You have already used this letter, pick another.\n")
        continue

    used.append(guess)

    if guess in word:
        print(f"{guess} is in the word!\n")
        for i, ch in enumerate(word):
            if ch == guess:
                blanks[i] = guess
    else:
        print("WRONG!\n")
        wrong += 1

# Final state & result
print(hangman[wrong])
print("Word:", " ".join(blanks))
if "".join(blanks) == word:
    print(f"\nCORRECT!!! The answer was: {word}")
    print(f"You beat the game on {difficulty} difficulty.")
else:
    print(f"\nGAME OVER. The answer was: {word}")