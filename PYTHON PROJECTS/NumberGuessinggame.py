import random
def num_guessing_game():
    print("Welcome to the Number Guessing Game!")
    secret_number = random.randint(1, 100)
    guess = None
    guess_count = 0
    guess_limit = 5
    out_of_guesses = False
    
    while guess!= secret_number and not(out_of_guesses):
        if guess_count < guess_limit:
           guess = int(input("Enter your guess (1-100): "))
           guess_count += 1
        else:
            out_of_guesses = True
            break
           
        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f" The number you guessed was {secret_number}.")
            break

num_guessing_game()