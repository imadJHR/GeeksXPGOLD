#exercices 1 

try:
    month_str = input("Enter a month number (1-12): ")
    month = int(month_str)
    if 3 <= month <= 5:
        season = "Spring "
    elif 6 <= month <= 8:
        season = "Summer "
    elif 9 <= month <= 11:
        season = "Autumn "
    elif month == 12 or month == 1 or month == 2:
        season = "Winter "
    else:
        season = "Invalid month number. Please enter a number from 1 to 12."

    print(season)

except ValueError:

    print("Invalid input. Please enter a valid number.")
    
#exercices 2
for number in range(1, 21):
    print(number)
#exercices 3
my_name = "imad"

while True:
    user_input = input("What is your name? ")

    if user_input == my_name:
        
        print(f"Welcome, {my_name}! You guessed it.")
        
        break
    else:
        print("That's not my name. Try again!")
#exercices 4

names = ['Samus', 'Cortana', 'V', 'Link', 'Mario', 'Cortana', 'Samus']


user_input = input("Enter a name to find its index: ")

if user_input in names:
    
    first_occurrence = names.index(user_input)
    
    print(f"The name '{user_input}' is first found at index: {first_occurrence}")
else:
    
    print(f"Sorry, the name '{user_input}' is not in the list.")
#exercices 5


try:
    num1 = float(input("Input the 1st number: "))

    
    num2 = float(input("Input the 2nd number: "))

    
    num3 = float(input("Input the 3rd number: "))

    greatest_number = max(num1, num2, num3)

   
    print(f"The greatest number is: {greatest_number}")

except ValueError:
    
    print("Invalid input. Please make sure you enter valid numbers.")
#exercices 6


import random

games_won = 0
games_lost = 0


while True:
    
    
  
    user_input_str = input("Guess a number from 1 to 9 (or type 'quit' to exit): ")

    if user_input_str.lower() == 'quit':
        print("Thanks for playing!")
        break 
    try:
        
        user_guess = int(user_input_str)
    except ValueError:
        print("Invalid input. Please enter a number or 'quit'.")
        continue
    if not 1 <= user_guess <= 9:
        print("Your guess is out of range. Please guess a number between 1 and 9.")
        continue
    random_number = random.randint(1, 9)

    print(f"The computer chose: {random_number}")
    if user_guess == random_number:
        print("🎉 Winner!")
        games_won += 1  
    else:
        print("Better luck next time.")
    print("-" * 20)

print("\n--- Game Over ---")
print(f"Total games won: {games_won}")
print(f"Total games lost: {games_lost}")


