import random

word = random.choice(["python", "apple", "coding"])
guessed = []

while True:

    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print(display)

    if "_" not in display:
        print("You Won ")
        break

    guess = input("Enter letter: ").lower()
    guessed.append(guess)