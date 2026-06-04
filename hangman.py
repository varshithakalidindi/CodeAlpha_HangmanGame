import random

words = ["python", "flower", "tiger", "bottle", "computer", "guitar", "mountain","chocolate","elephant"]


while True:

    secret_word = random.choice(words)

    guessed_letters = []

    print("\nChoose Difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        attempts = 8
        difficulty = "Easy"

    elif choice == "2":
        attempts = 5
        difficulty = "Medium"

    elif choice == "3":
        attempts = 3
        difficulty = "Hard"

    else:
        print("Invalid Choice! Medium selected by default.")
        attempts = 5
        difficulty = "Medium"

    print(f"\nDifficulty: {difficulty}")
    print("Welcome to Hangman Game!")

    won = False

    while attempts > 0:

        display_word = ""

        for letter in secret_word:

            if letter in guessed_letters:
                print(letter, end=" ")
                display_word += letter

            else:
                print("_", end=" ")
                display_word += "_"

        print()

        guess = input("Enter a letter: ").lower()

        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct Guess!")

        else:
            print("Wrong Guess!")
            attempts -= 1

        print("Attempts Left:", attempts)

        display_word = ""

        for letter in secret_word:

            if letter in guessed_letters:
                display_word += letter

            else:
                display_word += "_"

        if display_word == secret_word:
            print("\nCongratulations! You Won!")
            won = True
            break

    if not won:
        print("\nGame Over!")
        print("The word was:", secret_word)

    play_again = input("\nDo you want to play again? (y/n): ").lower()

    if play_again != "y":
        print("\nThanks for playing!")
        break