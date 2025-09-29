import random

valid_choices = ["rock", "paper", "scissors"]
# 0 = rock, 1 = paper, 2 = scissors
computer_choices = [0, 1, 2]

def userChoice(user_input):
    '''Validates and converts the user's input string to its corresponding integer value.'''
    while True:
        if user_input == "rock":
            return 0
        elif user_input == "paper":
            return 1
        elif user_input == "scissors":
            return 2
        else:
            user_input = input("Invalid choice. Please enter rock, paper, or scissors: ").strip().lower()

def computerChoice(comp_choice):
    '''Generates the computer's input'''
    # Computer Choice
    if comp_choice == 0:
        #comp_input = valid_choices[0]
        comp_input = 0
    elif comp_choice == 1:
        #comp_input = valid_choices[1]
        comp_input = 1
    elif comp_choice == 2:
        #comp_input = valid_choices[2]
        comp_input = 2
    return comp_input

def calculatePointsAndWhoWins(user_value, computer_value):
    user_score = 0
    computer_score = 0
    if user_value == 0 and computer_value == 1:
        print("Computer Wins")
        computer_score += 1
    elif user_value == 0 and computer_value == 2:
        print("You Win")
        user_score += 1
    elif user_value == 1 and computer_value == 0:
        print("You Win")
        user_score += 1
    elif user_value == 1 and computer_value == 2:
        print("Computer Wins")
        computer_score += 1
    elif user_value == 2 and computer_value == 0:
        print("Computer Wins")
        computer_score += 1
    elif user_value == 2 and computer_value == 1:
        print("You Win")
        user_score += 1
    else:
        print("It's a tie")
    return user_score, computer_score

def printResults(your_total_points, computer_total_points):
    print("Scores: ")
    print(f"\t     You: {your_total_points} points")
    print(f"\tComputer: {computer_total_points} points")

def textChoices(value):
    if value == 0:
        return valid_choices[0]
    elif value == 1:
        return valid_choices[1]
    elif value == 2:
        return valid_choices[2]

# Main program
score_1 = 0
score_2 = 0
while True:
    user_input = input("Enter rock, paper, or scissors or 'q' to quit. >> ").strip().lower()
    comp_input = random.randint(0, 2)

    if user_input == "q":
        print("Game Ended")
        break
    elif user_input in valid_choices:
        value1 = userChoice(user_input)
        value2 = computerChoice(comp_input)
        print("You chose:", textChoices(value1))
        print("Computer chose:", textChoices(value2))
        score_a, score_b = calculatePointsAndWhoWins(value1, value2)
        score_1 += score_a
        score_2 += score_b
    else:
        print("Invalid choice. Please choose rock, paper, or scissors, or 'q' to quit.")

if score_1 > 0 or score_2 > 0:
    printResults(score_1, score_2)
