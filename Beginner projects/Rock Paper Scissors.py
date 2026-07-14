# Version 1: very crude setup, but at least its functional. Improvements will come later

import random

print("Welcome to Rock-Paper-Scissors!")
print("The rules are as follows:")
print("Rock beats Scissors")
print("Scissors beats Paper")
print("Paper beats Rock")

choices = ["rock", "paper", "scissors"]

while True:
    choice = input("Enter your choice (rock, paper, scissors) or 'quit' to exit: ").lower()
    
    if choice == 'quit':
        print("Thanks for playing! Goodbye!")
        break
    
    cpu_choice = random.choice(choices)
    print(f"CPU chose: {cpu_choice}")
    
    if (cpu_choice == "rock" and choice == "scissors") or (cpu_choice == "scissors" and choice == "paper") or (cpu_choice == "paper" and choice == "rock"):
        print("You lose!")
        
    elif cpu_choice == choice:
        print("It's a tie!")
        
    elif (cpu_choice == "scissors" and choice == "rock") or (cpu_choice == "paper" and choice == "scissors") or (cpu_choice == "rock" and choice == "paper"):
        print("You win!")