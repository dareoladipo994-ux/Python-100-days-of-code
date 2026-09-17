#mathematical operators:
## () - Brackets
## ** - raised to the power of
## * or / (Multiplication or division)
## + or - (Addition or subtraction)

#Day 2 project: Tip calculator
print("Welcome to tip calculator!")
bill = float(input("What was the total bill?: $"))
tip = int(input("How much tip would you like to give? 10?, 12?, or 15?: ")) / 100 
people = int(input("How many people to split the bill?: "))
bill_with_tip = (tip * bill) + bill 

total = float(bill_with_tip / people)
final_amount = float(round(total, 2))

print(f"Each person should pay: ${final_amount}")