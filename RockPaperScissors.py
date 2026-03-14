import random
print("Welcome to the rock, paper, scissors game")
print('_'*50)
def play_game():
    while True:
        options = ["rock", "paper", "scissors"]
        user_choice = input("enter your choice(rock, paper, scissors: )").lower()

        if user_choice not in options:
            print("Invalid choice. Please enter 'rock', 'paper', or 'scissors'.")
            continue
        computer_choice  = random.choice(options)
        print(f"You chose {user_choice}, computer chose {computer_choice}.")
        if user_choice == computer_choice:
            print(f"Both players selected {user_choice}. It's a tie!!")
        elif user_choice == 'rock':
            if computer_choice == 'scissors':
                print("Rock smashes scissors!!! YOU WIN!!!")
            if computer_choice == 'paper':
                print("Paper covers rock!!! YOU LOSE.")
        elif user_choice == 'scissors':
            if computer_choice == 'rock':
                print("Rock smashes scissors!!! YOU LOSE.")
            if computer_choice == 'paper':
                print("Scissors cut paper!!! YOU WIN!!!")
        elif user_choice == 'paper':
            if computer_choice == 'rock':
                print("Paper covers rock!!! YOU WIN!!!")
            if computer_choice == 'scissors':
                print("Scissors cut paper!!! YOU LOST!!!")
        print('_'*50)
        print("Do you want to play again?\n1. yes\n2. no")
        User_input = input("Enter your choice(yes or no): ").lower()
        if User_input == 'yes':
            continue
        else:
            break
 
play_game()