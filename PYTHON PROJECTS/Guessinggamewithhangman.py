def hangman():
    secret_word = "giraffe"
    guessed_letters = []
    lives = 6

    hangman_stages = [
        """
           -----
           |   |
               |
               |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
               |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
           |   |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|   |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          /    |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
               |
        =========
        """
    ]

    print("🎮 Welcome to Hangman!")
    print("Guess the word:", "_ " * len(secret_word))

    while lives > 0:
        guess = input("Enter a letter: ").lower()

        if guess in secret_word and guess not in guessed_letters:
            guessed_letters.append(guess)
        else:
            lives -= 1
            print(hangman_stages[6 - lives])
            print(f"Lives left: {lives}")

        # Show current progress
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        print(display_word)

        if "_" not in display_word:
            print(" You win! The word was", secret_word)
            break

    if lives == 0:
        print(" Game Over! The word was", secret_word)

# Call the function
hangman()