import random
import art
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
# to run the while loop
runner = True
while runner :
     start_game = input("Do you want to play a game of blackjack ? Type 'y' or 'n':  ").lower()
     if start_game == "n":
         runner = False
     elif start_game != "y" and start_game != "n":
         print("You entered an invalid option.Please enter a valid option.")
         runner = True
     else:
         print(art.logo)
         user_cards = random.choices(cards, k=2)
         computer_cards = random.choices(cards)
         comp_first_score = sum(computer_cards)
         sum_1 = sum(user_cards)
         print(f"Your cards: {user_cards}, current score: {sum_1}")
         print(f"Computer's first card: {comp_first_score}")
         computer_final_score = sum(computer_cards)
         # blackjack condition
         if sum_1 == 22:
             sum_1 = 12
             user_cards.pop()
             user_cards.append(1)
         if sum_1 == 21:
             print(f"Your final hand: {user_cards}, final score: {sum_1}")
             print(f"Computer's final hand: {computer_cards}, final score: {computer_final_score}")
             print("Congratulations you win with a blackjack 😎")
             runner = True
         # other than blackjack condition
         else:
             runner_2 =True
             while runner_2:
                 choice_continue = input("Type 'y' to get another card or 'n' to pass.").lower()
                 # win or loss check
                 if choice_continue == "n":
                     print(f"Your final hand: {user_cards}, final score: {sum_1}")
                     computer_continues = random.choice(cards)
                     computer_cards.append(computer_continues)
                     computer_final_score = sum(computer_cards)
                     if computer_final_score == 22 and len(computer_cards) == 2:
                         computer_final_score = 12
                         computer_cards.pop()
                         computer_cards.append(1)
                     while computer_final_score <= 16:

                         # if score is 15 and got an ace(to avoid losing ace takes 1 value)
                         if  10 < computer_final_score <= 16:
                             computer_continues = random.choice(cards)
                             if computer_continues == 11:
                                 computer_continues = 1
                             computer_cards.append(computer_continues)
                             computer_final_score = sum(computer_cards)
                         else:
                             computer_continues = random.choice(cards)
                             computer_cards.append(computer_continues)
                             computer_final_score = sum(computer_cards)
                     print(f"Computer's final hand: {computer_cards}, final score: {computer_final_score}")
                     if computer_final_score > 21:
                         print("Opponent went over 21 . You won 😁")
                     elif computer_final_score > sum_1:
                         print("You lose 😢")
                     elif computer_final_score < sum_1:
                         print("You won 😁")
                     else:
                         print("Game draw.")
                     runner_2 = False
                 elif choice_continue == "y":
                     if 10 < sum_1 <= 20:
                         user_cards_2 = random.choice(cards)
                         if user_cards_2 == 11:
                             user_cards_2 = 1
                         user_cards.append(user_cards_2)
                         sum_1 = sum(user_cards)
                         print(f"Your cards: {user_cards}, current score: {sum_1}")
                         print(f"Computer's first card: {comp_first_score}")
                     else:
                         user_cards_2 = random.choice(cards)
                         user_cards.append(user_cards_2)
                         sum_1 = sum(user_cards)
                         print(f"Your cards: {user_cards}, current score: {sum_1}")
                         print(f"Computer's first card: {comp_first_score}")

                     if sum_1 > 21:
                         print(f"Your final hand: {user_cards}, final score: {sum_1}")
                         print(f"Computer's final hand: {computer_cards}, final score: {computer_final_score}")
                         print("Your score exceeded 21. You lose 😢")
                         runner_2 = False
                     else:
                         runner_2 = True




