# # # Write a dice rolling game program
# # # Write a python program that keeps asking the user if they want to roll the dice,
# # # It should ask them to choose a yes/no or y/n as answer
# # # If the user inputs 'yes' or 'y', generate 2 random dice numbers,
# # # If the user enters another value rather than 'yes' or 'y' or 'no' or 'n',
# # # tell them 'Invalid choice!' and continue the game
# # # If the user inputs 'no' or 'n', tell them 'Thanks for playing!', then terminate the game.

# # solution:
# # 1. Ask the user if they want to roll the dice
# # 2. if user enters 'yes' or 'y', :
# #     generate 2 random dice numbers
# # print those numbers
# # 3. if the user enters 'no' or 'n':
# #     print Getout and end game
# # 4. Else:
# #     print invalid choice and input a valid choice and continue with the game
# # CODE

# import random
# while True:

#     user_input = input(
#         'Do you want to roll dice? (y/n) or (yes/no): ').lower().strip()
#     if user_input == 'yes':
#         dice1 = random.randint(1, 6)
#         dice2 = random.randint(1, 6)
#         print(f"({dice1} and {dice2})")

#     elif user_input == 'no':
#         print('walk away')
#         break
#     else:
#         print('invalid choice!')

# REVERSE A STRING
# user_input = input('input anything please')
# reversed_input = user_input[::-1]
# print("reversed input is:", reversed_input)

# # REVERSE A GROUP OF WORDS
# user_input = input('enter your sentence:')
# words = user_input.split()
# # print(words)
# reversed_words = words[::-1]
# # print(reversed_words)
# result = " ".join(reversed_words)
# print(result)


user_input = input('enter your sentence:')
words = user_input.split()
reversed_words = words[::-1]
result = " ".join(reversed_words)
print(result)
