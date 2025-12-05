# take input from the user
# if the choice is not valid
    #print an error
# let the computer make a choice
# print choices(emojis)
# determine the winner
# ask if the user wants to continue
# if not
    #terminate   
import random
ROCK='r'
PAPER='p'
SCISSOR='s'
emojis={ROCK:'🪨',
        PAPER:'📃',
        SCISSOR:'✂️'}
choices=tuple(emojis.keys())

def get_user_choice():
    while True:
        user_choice=input("Rock,Paper or Scissors? (r/p/s): ").lower()
        if user_choice in choices:
            return user_choice
        else:
            print("invalid choice")



def display_choices(user_choice,computer_choice):
    print(f'You chose {emojis[user_choice]}')   
    print(f'Computer chose {emojis[computer_choice]}')

def determine_winner(user_choice,computer_choice):
    if user_choice==computer_choice:
        print('Tie!')
    elif(
        (user_choice==ROCK and computer_choice==SCISSOR) or
        (user_choice==SCISSOR and computer_choice==PAPER) or
        (user_choice==PAPER and computer_choice==ROCK)
    ):
        print("You win!")
    else:
        print("You lose!")
def play():
    while True:
        user_choice=get_user_choice()

        computer_choice=random.choice(choices)

        display_choices(user_choice,computer_choice)

        determine_winner(user_choice,computer_choice)

        should_continue=input('Continue? (y/n): ')
        if should_continue=='n':
            break

play()