import random

HANGMAN_STAGES = [
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    =========""",
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    =========""",
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    =========""",
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    =========""",
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    =========""",
    """
       ------
       |    |
       |    O
       |
       |
       |
    =========""",
    """
       ------
       |    |
       |
       |
       |
       |
    ========="""
]

WINNER_ART = """
    \\O/
     |
    / \\
   
  YOU WIN!
"""

word_list = ['python', 'java', 'kotlin', 'javascript']
chosen_word = random.choice(word_list)
word_length = len(chosen_word)
display = ['_'] * word_length
lives = 6
print("Welcome to Hangman!")
print(HANGMAN_STAGES[lives])
while lives > 0 and '_' in display:
    guess = input("Guess a letter: ").lower()
    if guess in display:
        print(f"You've already guessed '{guess}'. Try again.")
        continue
    if guess in chosen_word:
        for index, letter in enumerate(chosen_word):
            if letter == guess:
                display[index] = guess
        print("Good guess!")
    else:
        lives -= 1
        print(f"Wrong guess. You have {lives} lives left.")
    print(HANGMAN_STAGES[lives])
    print(' '.join(display))
    print()
if '_' not in display:
    print(WINNER_ART)
    print("Congratulations! You've guessed the word correctly.")
else:
    print(HANGMAN_STAGES[0])
    print(f"Game over! The word was '{chosen_word}'.")