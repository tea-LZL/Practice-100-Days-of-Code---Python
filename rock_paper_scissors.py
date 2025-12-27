import random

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


input("\n\nWelcome to Rock, Paper, Scissors! Press Enter to start the game.")
try :
    user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))
except ValueError:
    user_choice = -1
finally:
    if user_choice < 0 or user_choice > 2:
        print("You typed an invalid number, you lose!")
    else:
        computer_choice = random.randint(0, 2)

        choices = [rock, paper, scissors]
        print(f"You chose:\n\033[92m{choices[user_choice]}\033[0m")
        print(f"Computer chose:\n\033[91m{choices[computer_choice]}\033[0m")

        if user_choice == computer_choice:
            print("It's a draw!")
        elif (user_choice == 0 and computer_choice == 2) or (user_choice == 1 and computer_choice == 0) or (user_choice == 2 and computer_choice == 1):
            print("\n\033[92mYou win!\033[0m")
        else:
            print("\033[92mYou lose!\033[0m")
        print("\n\n")