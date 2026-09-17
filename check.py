import random 

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
number = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '@', '&', '$', '%', '(', ')', '*', '+']

print("Welcome to Pypassword generator!")
nr_letters = int(input("How many letters would you like in your password?:\n")) # asks user for an input
nr_number = int(input("How many numbers would you like in your password?\n")) # asks user for an input
nr_symbols = int(input("How many symbols would you like in your password?\n")) # asks user for an input

password_list = [] 

for char in range(0, nr_letters): # sets the range for the output to be produced
    password_list += random.choice(letters) # updates the password list with the random leletters generated

for char in range(0, nr_number): 
    password_list += random.choice(number)

for char in range(0, nr_symbols):
    password_list += random.choice(symbols)

password = ""

random.shuffle(password_list) 

for char in password_list: # assigns a new variable to the password list
    password += char  # updates the password with the new variable created

print(password)