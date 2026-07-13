import random
with open("best_attempt.txt") as file:
    content = file.read()
    print(f"Current best attempt : {content}.")
def user_guess():
    guess = int(input("Guess a number between 1 to 100: "))
    return guess

def random_number():
    random_no = random.randint(1,100)
    return random_no

user_guess = user_guess()
random_number = random_number()
def check_guess(a,b):
    attempts = 0
    game_over = False
    while not game_over:
        if a == b:
            attempts += 1
            print("Congratulations you guessed the correct number.")
            game_over = True
        elif a > b:
            attempts += 1
            print("Your guess is too high.Try again.")
            a = int(input("Guess a number between 1 to 100: "))
        else:
            attempts += 1
            print("Your guess is too low.Try again.")
            a = int(input("Guess a number between 1 to 100: "))
    return attempts
no_attempts = check_guess(user_guess, random_number)
print(f"Number of attempts : {no_attempts}")
with open("best_attempt.txt", "w") as file:
    if int(content) > no_attempts:
        content = file.write(str(no_attempts))
    else:
        content = file.write(content)
with open("best_attempt.txt") as file:
    content = file.read()
    print(f"Best attempt : {content}")





