import random

# rand_num = random.randint(2, 100)
# print(rand_num)

# rand_new = random.random() * 10
# print(round(rand_new))

# coin_flip = random.randint(0, 5)
# print(coin_flip)
# if coin_flip == 0:
#     print("Heads")
# elif coin_flip >= 1 <= 3:
#     print("Not head or tail")
# else:
#     print("tails")

# fruits = ["Apple", "Banana", "etc"]

# fruits.append("Star fruit")

# fruits.extend(["Cherry", "watermelon"])

# print(fruits)


#bill Game

# friends = ["Alice", "Bob", "Charlie", "David", "Emmanuel"]

#option 1
# rand_func = random.randint(0, 4)

# if rand_func == 0:
#     print(friends[0])
# elif rand_func == 1:
#     print(friends[1])
# elif rand_func == 2:
#     print(friends[2])
# elif rand_func == 3:
#     print(friends[3])
# else:
#     print(friends[4])

#option 2
# print(random.choice(friends))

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
---'    ____)____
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
# print("What do you want to choose? Type 0 for rock 1 for Paper, and 2 for Scissors: ")
# user_input = int(input(""))

# computer_input = random.randint(0, 2)

# if user_input == 0:
#     print(rock)
# elif user_input == 1:
#     print(paper)
# else:
#     print(scissors)

# choices = [rock, paper, scissors]

# print("Computer Chose: ")
# print(random.choice(choices))


# if computer_input == user_input:
#     print("You win")
# else:
#     print("You lose")
#                                           - mine

#solution
user_choice = int(input("What do you choose? Type 0 for rock, 1 for paper, 2 for scissors\n"))

set = [rock, paper, scissors]

if user_choice >= 0 and user_choice  <= 2:
    print(set[user_choice])

computer_choice = random.randint(0, 2)
print("Computer chose:")
print(set[computer_choice])

if user_choice >= 3 or user_choice < 0:
    print("You typed an invalid number")
elif computer_choice == 0 and user_choice == 2:
    print("You lose")
elif user_choice == 0 and computer_choice == 2:
    print("You win")
elif user_choice == computer_choice:
    print("Its a draw")
elif computer_choice > user_choice:
    print("You lose")
elif user_choice > computer_choice:
    print("You win")
else:
    print("You typed an invalid number!")

