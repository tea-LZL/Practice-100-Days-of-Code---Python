import random


letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
uppercase_letters = [letter.upper() for letter in letters]
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

def check_password_strength(password):
    length_criteria = len(password) >= 8
    uppercase_criteria = any(char.isupper() for char in password)
    lowercase_criteria = any(char.islower() for char in password)
    number_criteria = any(char.isdigit() for char in password)
    symbol_criteria = any(char in symbols for char in password)

    criteria_met = sum([length_criteria, uppercase_criteria, lowercase_criteria, number_criteria, symbol_criteria])

    if criteria_met == 5:
        return "Strong"
    elif criteria_met >= 3:
        return "Moderate"
    else:
        return "Weak"

def check_negative_input(value):
    if value < 0:
        raise ValueError("Negative values are not allowed.") 


print("Welcome to the PyPassword Generator!")
try:
    nr_letters = int(input("Set number of letters: "))
    check_negative_input(nr_letters)
    nr_uppercase_letters = int(input("Set number of uppercase letters: "))
    check_negative_input(nr_uppercase_letters)
    nr_symbols = int(input("Set number of symbols: "))
    check_negative_input(nr_symbols)
    nr_numbers = int(input("Set number of numbers: "))
    check_negative_input(nr_numbers)
    generated_password = ""
    for letter in range(nr_letters):
        generated_password += random.choice(letters)
    for uppercase_letter in range(nr_uppercase_letters):
        generated_password += random.choice(uppercase_letters)
    for symbol in range(nr_symbols):
        generated_password += random.choice(symbols)
    for number in range(nr_numbers):
        generated_password += random.choice(numbers)
    
    randomized_password = ''.join(random.sample(generated_password, len(generated_password)))
    print(f"Your generated password is:\n{randomized_password}")
    strength = check_password_strength(randomized_password)
    print(f"Password Strength: {strength}")
except ValueError:
    print("Invalid input. Please enter numeric values.")
    exit()
