import random
import hangman_words as hangman_words
import hangman_art as hangman_art
stages = [
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
      |
      |
      |
      |
=========
"""
]

from hangman_art import logo
print(logo)


from hangman_words import words
word_list = words

word = random.choice(word_list)
print(word)

word_length = len(word)

placeholder = ""
for space in range(word_length):
    placeholder += "_"
print(f"Word to guess: {placeholder}")

game_over = False
guessed_letter = []
lives = 6

while not game_over:

    print(f"************************ {lives} lives left ************************")
    user_input = input("Guess a letter: ").lower()
    if user_input in guessed_letter:
        print(f"You've already guessed {user_input}")
        continue
    if user_input == "":
        print("Please enter a letter")
        continue

    display = ""

    for letter in word:
        if letter == user_input:
            display += letter
            guessed_letter.append(user_input)
        elif letter in guessed_letter:
            display += letter
        else:
            display += "_"

    print(display)

    if user_input not in word:
        lives -= 1
        print(f"You guessed {user_input}, that's not in the word. You lose a life.")
        print(stages[lives])
        if lives == 0:
            game_over = True
            print("************************ You lose! ************************")
            print(f"Game Over! you got hanged, the word was {word}")
        continue
    

    if "_" not in display:
        game_over = True
        print("************************ You win! ************************")
        print(f"Congratulations! The word is {word}")

    print(stages[lives])