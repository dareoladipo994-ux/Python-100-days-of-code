# Modulo Operator(%): It prints out the remainder after performing division
# Example:
# print("Welcome!!")
# number = int(input("Enter a number: "))

# if number % 2 == 0:
#     print("This is an even number")
# else:
#     print("This is an odd number")

# # #roller coaster practice
# print("Welcome to roller coaster ")
# height = int(input("Enter Your Height in cm: "))
# bill = 0

# if height >= 120:
#     print("You can ride the roller coaster!")
#     age = int(input("What is your age: "))
#     if age <= 12:
#         bill = 5
#         print("Children's ticket is $5")
#     elif age <= 18:
#         bill = 7
#         print("Youth ticket is $7")
#     elif age >= 45 and age <= 55:
#         print("Free ride")
#     else:
#         bill = 12
#         print("Adult ticket is $12")

#     want_photo = input(
#         "Do you want to take photos answer y for yes, and n for no: ")
#     if want_photo == "y":
#         bill += 3
#     print(f"Your total is ${bill}")
# else:
#     print("You have to grow taller before you can ride!")


# #pizza order practice
# print("Welcome to python pizza delivery!")
# size = input("What size of pizza do you want? S,M or L: ").upper()
# pepperoni = input("Do you want pepperoni in your pizza? Y or N: ").upper()
# extra_cheese = input("Do you want extra cheese? Y or N: ").upper()

# #Calculate the amount for each size of the pizza
# bill = 0
# if size == "S":
#     bill += 15
# elif size == "M":
#     bill += 20
# elif size == "L":
#     bill += 25
# else:
#     print("You inputed a wrong command!")

# #Calculate the extra amount for the pepperoni
# if pepperoni == "Y":
#     if size == "S":
#         bill += 2
#     else:
#         bill += 3

# # work out the final amunt if they want cheese or not
# if extra_cheese == "Y":
#     bill += 1

# print(f"Your total is {bill}")

#Day 3: Treasure Island

print('''
    *******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
*******************************************************************************
''')
print("Welcome to treasure island. Your mission is to find the treasure")
print("You are at a cross road. Where do you want to go?")
decision1 = input("Type left or right?: ").lower()
if decision1 == "left":
    print("You've come to a lake. There is an island in the middle of the lake")
    decision2 = input('''Will you like to "swim" or "wait": ''').lower()
    if decision2 == "swim":
        print("You safely swim across")
        decision3 = input('''You get to a door. Pick your choice out of three doors: "red" "blue" or "yellow": ''').lower()
        if decision3 == "yellow":
            print("You found the treasure successfully!! Congratulations⭐⭐")
        else:
            print("You picked the wrong door, Game Over")
    else:
        print("You drowned in the sea")
else:
    print("You fell into a hole, game over!")