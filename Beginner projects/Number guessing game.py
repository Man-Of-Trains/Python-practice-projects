import random

low = input("Enter the lower bound:")
high = input("Enter the upper bound:")

number = random.randint(int(low), int(high))

print("You only have 10 chances to guess the number between", low, "and", high)

chances = 10

while chances > 0:
    guess = input("Enter your guess:")
    
    if int(guess) < number:
        print("Your guess is too low.")
    elif int(guess) > number:
        print("Your guess is too high.")
    else:
        print("Congratulations! You guessed the number correctly.")
        break
    
    chances = chances - 1
    
    if chances == 0:
        print("Sorry, you have no chances left. The number was", number)
        break
    
    print("You have", chances, "chances left.")