import random
def play_game():
    print("welcome to snake watr gun game")
    youdict = {
        's' : "snake",
        'g' : "gun",
        'w' : "water"
    }
    player_input = input("enter you choice: ")
    player_choice = youdict[player_input]
    computer_choice = random.choice(["snake" , "gun" , "water"])
    print(f"the computer choose {computer_choice} and you choose {player_choice}")
    if player_choice == computer_choice:
        print("it's a tie")
    elif player_choice == "gun" and computer_choice == "snake":
        print("you win")

    elif player_choice == "snake" and computer_choice == "gun":
        print("computer win")

    elif player_choice == "water" and computer_choice == "snake":
        print("computer win")

    elif player_choice == "snake" and computer_choice == "water":
        print("you win")

    elif player_choice == "water" and computer_choice == "gun":
        print("you win")

    elif player_choice == "gun" and computer_choice == "water":
        print("computer win")
    else:
        print("something went wrong.")
play_game()