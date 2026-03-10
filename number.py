import random

def guess_number(number, chances):
    
    if chances == 0:
        print("Game Over! The number was:", number)
        return

    guess = int(input("Enter your guess: "))

    if guess == number:
        print("Correct! You guessed the number.")
        return

    elif guess < number:
        print("Too low")

    else:
        print("Too high")

    # recursion call
    guess_number(number, chances - 1)


def start_game():

    number = random.randint(1, 10)
    print("Guess a number between 1 and 10")

    for i in range(1):   # for loop used to start the game
        guess_number(number, 5)   # function call with recursion


start_game()