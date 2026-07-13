from art_mani import logo
import random

print(logo)
print("""Welcome to the number guessing game.
I am thinking of a number from 1 to 100.""")
difficulty = input("Choose your difficulty ,'easy' or 'hard' :").lower()
def guess(hardness):
    # Generate a random integer between 1 and 100
    random_number = random.randint(1, 100)
    no_of_attempts=True
    if hardness == "easy":
        no_of_attempts = 10
    elif hardness == "hard":
        no_of_attempts = 5
    print(f"You have {no_of_attempts} attempts to guess the number.")
    while no_of_attempts:
        guess = int(input("Make a guess :"))
        if guess > random_number:
            no_of_attempts -= 1
            if no_of_attempts != 0:
                print("""Too high.
Guess again.""")
                print(f"You have {no_of_attempts} attempts to guess the number.")
        elif guess < random_number :
            no_of_attempts -= 1
            if no_of_attempts != 0:
                print("""Too low.
Guess again.""")
                print(f"You have {no_of_attempts} attempts to guess the number.")

        else:
            no_of_attempts -= 1
            print(f"You got it the answer was {guess}.")
            return
    if no_of_attempts == 0 :
        print("You have run out of guesses.")
        no_of_attempts = False
guess(difficulty)