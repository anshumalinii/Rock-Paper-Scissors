import random

choices = ["rock", "paper", "scissors"]

while True:
    user = input("Enter Rock, Paper, or Scissors: ").lower()

    if user not in choices:
        print("Invalid Choice!")
        continue

    computer = random.choice(choices)

    print("Computer chose:", computer)

    if user == computer:
        print("It's a Tie!")

    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You Win!")

    else:
        print("You Lose!")

    play_again = input("Play Again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for Playing!")
        break