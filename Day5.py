#loops
# fruits = ["Apple", "Banana", "Cherry"]

# for whole in fruits:
#     print(whole)
#     print(whole + "Pie")
# print(fruits)



# student_scores = [200, 300, 400, 500, 600, 700, 800, 900, 1000]

# max_score = 0

#Addition of the scores in student_scores
# for score in student_scores:
#     sum += score

# print(sum)

#finding the maximum number in student_scores
# for score in student_scores:
#     if score > max_score:
#         max_score = score

# print(max_score)

#Adding the total numbers in the range
# final = 0
# for number in range(1, 101):
#     final += number
# print(final)


#Day 5 Project: Pypassword Generator
import random 

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
number = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '@', '&', '$', '%', '(', ')', '*', '+']

print("Welcome to Pypassword generator!")
nr_letters = int(input("How many letters would you like in your password?:\n"))
nr_number = int(input("How many numbers would you like in your password?\n"))
nr_symbols = int(input("How many symbols would you like in your password?\n"))

# easy method:

# password = ""
# for char in range(0, nr_letters):
#     password += random.choice(letters)

# for char in range(0, nr_number):
#     password += random.choice(number)

# for char in range(0, nr_symbols):
#     password += random.choice(symbols)

# print(password)

# hard method
password_list = []
for char in range(0, nr_letters):
    password_list += random.choice(letters)

for char in range(0, nr_number):
    password_list += random.choice(number)

for char in range(0, nr_symbols):
    password_list += random.choice(symbols)

random.shuffle(password_list)

password = ""
for char in password_list:
    password += char

print(f"Your password is {password}")


