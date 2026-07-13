#TODO 1 - PRINT LOGO
import art
import game_data
import random
print(art.logo)

#TODO 2 - CHOOSE RANDOM PERSON FROM DATA A AND B AND TELL ABOUT THEM
def person():
    length_data=len(game_data.data)
    option_a = random.randint(0,length_data-1)
    option_b = random.randint(0,length_data-1)
    while option_b == option_a :
        option_b = random.randint(0, length_data-1)
    option_a_name = game_data.data[option_a]["name"]
    option_a_profession = game_data.data[option_a]["description"]
    option_a_country = game_data.data[option_a]["country"]
    option_b_name = game_data.data[option_b]["name"]
    option_b_profession = game_data.data[option_b]["description"]
    option_b_country = game_data.data[option_b]["country"]
    print(f"Compare A: {option_a_name} , a {option_a_profession} from {option_a_country}.")
# TODO 3 - PRINT VS LOGO BETWEEN A AND B
    print(art.vs)
    print(f"Against B: {option_b_name} , a {option_b_profession} from {option_b_country}.")

    score = 0
    win = True
    while win:
        option_a_followers = game_data.data[option_a]["follower_count"]
        option_b_followers = game_data.data[option_b]["follower_count"]
# TODO 4 - TELL USER TO GUESS
        guess = input(f"Who has more followers? Type 'A' or 'B': ").upper()
# TODO 5 - IF USER IS RIGHT ADD SCORE ELSE TELL GAME OVER AND PRINT THE FINAL SCORE
        if guess == "A" and option_a_followers < option_b_followers :
            print(f"Sorry, that's wrong. Final score: {score}")
            win =False
        elif guess == "A" and option_b_followers < option_a_followers :
# TODO 6 - REPEAT THE RANDOM FOR OPTION B AND PREVIOUS OPTION B IS NEXT OPTION A
            score += 1
            print(f"You're right! Current score: {score}")
            print(f"Compare A: {option_b_name} , a {option_b_profession} from {option_b_country}.")
            option_a=option_b
            option_b = random.randint(0, length_data - 1)
            if option_b == option_a:
                option_b = random.randint(0, length_data - 1)
            option_b_name = game_data.data[option_b]["name"]
            option_b_profession = game_data.data[option_b]["description"]
            option_b_country = game_data.data[option_b]["country"]
            print(art.vs)
            print(f"Against B: {option_b_name} , a {option_b_profession} from {option_b_country}.")
        elif guess == "B" and option_b_followers < option_a_followers :
            print(f"Sorry, that's wrong. Final score: {score}")
            win =False
        elif guess == "B" and option_a_followers < option_b_followers :
# TODO 6 - REPEAT THE RANDOM FOR OPTION B AND PREVIOUS OPTION B IS NEXT OPTION A
            score += 1
            print(f"You're right! Current score: {score}")
            print(f"Compare A: {option_b_name} , a {option_b_profession} from {option_b_country}.")
            option_a=option_b
            option_b = random.randint(0, length_data - 1)
            if option_b == option_a:
                option_b = random.randint(0, length_data - 1)
            option_b_name = game_data.data[option_b]["name"]
            option_b_profession = game_data.data[option_b]["description"]
            option_b_country = game_data.data[option_b]["country"]
            print(art.vs)
            print(f"Against B: {option_b_name} , a {option_b_profession} from {option_b_country}.")
person()



