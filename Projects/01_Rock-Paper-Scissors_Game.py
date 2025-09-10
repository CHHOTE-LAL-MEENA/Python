import random

choices = {'r': 1, 'p': -1, 's': 0}
reversed_choices = {1: "Rock", -1: "Paper", 0: "Scissors"}

while True:
    computer = random.choice([1, -1, 0])
    youstr = input("Enter your choice (r for Rock, p for Paper, s for Scissors): ").lower()
    if youstr not in choices:
        print("Invalid choice. Please enter 'r', 'p', or 's'.")
        continue
    you = choices[youstr]
    print(f"You chose {reversed_choices[you]}")
    print(f"Computer chose {reversed_choices[computer]}")
    if(computer==you):
        print("Its a Draw.");
    else:
        if((computer-you) == -2 or (computer-you) == 1):
            print("You Win!");
        else:
            print("You Lose!");
    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != 'yes':
        print("Thanks for playing! Goodbye.")
        break