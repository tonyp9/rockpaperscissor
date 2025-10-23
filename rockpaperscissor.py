import art
import random
images = [art.rock,art.paper,art.scissors]
user = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for scissors. \n"))
if user >= 0 and user <=2:
    print(images[user])
    pc = random.randint(0,2)
    print("Computer chose:")
    print(images[pc])
    if user == 0:
        if pc == user:
            print("It's a draw!")
        elif pc == 1:
            print("You lost the game, try again!")
        else:
            print("You won the game!")
    elif user == 1:
        if pc == user:
            print("It's a draw!")
        elif pc == 0:
            print("You won the game!")
        else:
            print("You lost the game, try again!")
    else:
        if pc == user:
            print("It's a draw!")
        elif pc == 0:
            print("You lost the game, try again!")
        else:
            print("You won the game!")
else:
    print("Invalid number.")
    
