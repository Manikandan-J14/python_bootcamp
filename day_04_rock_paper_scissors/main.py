rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
choice=int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))
import random
options=[rock,paper,scissors]
x=len(options)
computer_choice=random.randint(0,x-1)
if 0<= choice <=2:
    print(options[choice])
    print("computer chose")
    print(options[computer_choice])
if choice == 0 :
    if  computer_choice == 2:
        print("You win!")
    elif computer_choice == 1:
        print("You lose!")
    elif computer_choice == 0 :
        print("it's a draw")
elif choice == 1 :
    if  computer_choice == 0:
        print("You win!")
    elif computer_choice == 2:
        print("You lose!")
    elif computer_choice == 1:
        print("it's a draw")
elif choice == 2 :
    if  computer_choice == 1:
        print("You win!")
    elif computer_choice == 0:
        print("You lose!")
    elif computer_choice == 2:
        print("it's a draw")
else:
    print("You typed an invalid number, you lose!")
#also use elif so u can complete in 6 lines of code.
