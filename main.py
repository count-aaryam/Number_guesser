import random

game_running=True

while game_running:
    print(
    '''
Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100.
You have 5 chances to guess the correct number.

Please select the difficulty level:
1. Easy (10 chances)
2. Medium (5 chances)
3. Hard (3 chances)

    '''
)
    solution=random.randint(1,100)
    number_of_chances=None
    while True:
        try:
            input_1=int(input("> "))
            if 1<=input_1<=3:
                break
            else:
                print("please enter a valid number between 1 to 3")
        except ValueError:
            print("Please enter a valid integer between 1 to 3")
        
    if input_1==1:
        number_of_chances=10
    elif input_1==2:
        number_of_chances=5
    elif input_1==3:
        number_of_chances=3
    else:
        print("Invalid Input")

    guess_state=False
    for i in range(1,number_of_chances+1):

        while True:
            try:
                guess=int(input(f"guess {i} > "))
                break
            except ValueError:
                print("please enter a valid integer")
                
        if guess==solution:
            print("Congratulations!Correct Answer")
            guess_state=True
            break
        elif guess<solution:
            print("Guess Higher")
        else:
            print("Guess lower")
    if not guess_state:
        print("Sorry ran out of chances! Good try")
    print("")

    while True:
        user_int2=input("Do you want to play again Y/n: ")
        if user_int2.lower()=="y" or user_int2.upper()=="n":
            break
        else:
            print("please enter a valid input")
            continue

    if user_int2.lower()=="y":
        game_runnin=True
    else:
        game_running=False


    
    
    





