# # Write a dice rolling game program
# # Write a python program that keeps asking the user if they want to roll the dice,
# # It should ask them to choose a yes/no or y/n as answer
# # If the user inputs 'yes' or 'y', generate 2 random dice numbers,
# # If the user enters another value rather than 'yes' or 'y' or 'no' or 'n',
# # tell them 'Invalid choice!' and continue the game
# # If the user inputs 'no' or 'n', tell them 'Thanks for playing!', then terminate the game.

# solution:
# 1. Ask the user if they want to roll the dice
# 2. if user enters 'yes' or 'y', :
#     generate 2 random dice numbers
# print those numbers
# 3. if the user enters 'no' or 'n':
#     print Getout and end game
# 4. Else:
#     print invalid choice and input a valid choice and continue with the game
# CODE

import random
while True:

    user_input = input('Do you want to roll dice? (y/n) or (yes/no): ')
    if user_input == 'yes':
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        print(f"({dice1} and {dice2})")

    elif user_input == 'no':
        print('walk away')
        break
    else:
        print('invalid choice!')
