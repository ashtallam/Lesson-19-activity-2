import random
while True:
    user_action=input("rock, paper, scissors?: ")
    possible_actions=["rock","paper","scissors"]
    computer=random.choice(possible_actions)
    print("You chose",user_action,"and the computer chose",computer)
    if user_action==computer:
        print("It's a tie!")
    elif user_action=="rock":
        if computer=="scissors":
            print("You win!")
        else:
            print("You lose!")
    elif user_action=="paper":
        if computer=="rock":
            print("You win!")
        else:
            print("You lose!")
    elif computer=="paper":
        if computer=="rock":
            print("You win!")
        else:
            print("You lose!")
    play_again=input("Play again? (y/n):")
    if play_again != "y":
        break