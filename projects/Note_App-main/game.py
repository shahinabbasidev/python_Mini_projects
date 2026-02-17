#import and global variabels
import random
USER_CHOICES = ["rock","paper","scissor"]


#create a funcktion user input
def get_user_input():
    choice = input('choose this options ["rock","paper","scissor"]:')
    
    while choice not in USER_CHOICES:
        choice = input('choose this options ["rock","paper","scissor"]:')
    return choice

#create a funcktion to get pc input
def get_pc_input():
    pc_choise = random.choice(USER_CHOICES)
    print(f"pc_choise was : {pc_choise}")
    return pc_choise

#compar and determind which is the winner
def determind_winner(user_input,pc_input):
    if user_input == pc_input:
        print("DRAW!")
    elif (
        (user_input == "rock" and pc_input == "scissor") or
        (user_input == "scissor" and pc_input == "paper") or
        (user_input == "paper" and pc_input == "rock")
    ):
        print("user won")
    else:
        print("user lose")

#create a main function as the runner
def main():
    user_input = get_user_input()
    pc_input = get_pc_input()
    determind_winner(user_input,pc_input)
    print("end of program")

#make and iteration to doing a game as much as we need
answer = "y"
while answer == "y":
    main()
    answer = input("Do you want to contineu (y/n) :")
        