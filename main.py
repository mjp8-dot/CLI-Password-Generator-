import string 
import secrets 
import time
import random

small_letter = list(string.ascii_lowercase)
big_letters = list(string.ascii_uppercase)
special_char = list(string.punctuation)
numbers = list(string.digits)


def basic():
    temp = []
    for i in range (1,7):       # lower
        temp.append(secrets.choice(small_letter))
    for i in range (1,3):       # upper
        temp.append(secrets.choice(numbers))
    password = ''.join(temp)
    return password
    
def med():
    temp = []
    for i in range (1,5):       # lower
        temp.append(secrets.choice(small_letter))
    for i in range (1,5):       # nums
        temp.append(secrets.choice(numbers))
    for i in range (1,3):       # upper
        temp.append(secrets.choice(big_letters))
    random.shuffle(temp)
    password = ''.join(temp)
    return password

def strong():
    temp = []
    for i in range (1,6):       # lower
        temp.append(secrets.choice(small_letter))
    for i in range (1,4):       # nums
        temp.append(secrets.choice(numbers))
    for i in range (1,4):       # upper
        temp.append(secrets.choice(big_letters))
    for i in range (1,4):       # symbols
        temp.append(secrets.choice(special_char))
    random.shuffle(temp)
    password = ''.join(temp)
    return password

def sup_strong():
    temp = []
    for i in range (1,6):       # lower
        temp.append(secrets.choice(small_letter))
    for i in range (1,7):       # nums
        temp.append(secrets.choice(numbers))
    for i in range (1,6):       # upper
        temp.append(secrets.choice(big_letters))
    for i in range (1,7):       # symbols
        temp.append(secrets.choice(special_char))
    random.shuffle(temp)
    random.shuffle(temp)
    password = ''.join(temp)
    return password

def custom(length, lower, upper, digits, symb):
    pool = []
    password = []
    if lower == 'y':
        pool += small_letter
    
    if upper == 'y':
        pool += big_letters

    if digits == 'y':
        pool += numbers

    if symb == 'y':
        pool += special_char
    
    for i in range (1,length+1):
        password.append(secrets.choice(pool))
    
    password = ''.join(password)
    return password

def exit():
    print("Exiting Program.....")
    time.sleep(3)
    print("Terminated")


while True:
    title = '''
    ===========PASSWORD GENERATOR===========

    1. Generate Basic Password
    2. Generate Medium Password
    3. Generate Strong Password
    4. Generate Super Strong Password
    5. Custom Password
    6. Exit
    ''';print(title.center(130))

    choice = int(input("Select an option (1-6): "))

    match choice: 
        case 1:
            print("Generating Password....")
            time.sleep(1)
            print("===========================")
            print("STRENGTH : BASIC\n")
            print(f"PASSWORD : {basic()}")
            print("===========================")
            back = input("Back to Main Menue ? (y/n) : ")
            if back == 'n':
                exit()
                break

        case 2:
            print("Generating Password....")
            time.sleep(2)
            print("===========================")
            print("STRENGTH : MEDIUM\n")
            print(f"PASSWORD : {med()}")
            print("===========================")
            back = input("Back to Main Menue ? (y/n) : ")
            if back == 'n':
                exit()
                break

        case 3:
            print("Generating Password....")
            time.sleep(3)
            print("===========================")
            print("STRENGTH : STRONG\n")
            print(f"PASSWORD : {strong()}")
            print("===========================")
            back = input("Back to Main Menue ? (y/n) : ")
            if back == 'n':
                exit()
                break

        case 4:
            print("Generating Password....")
            time.sleep(3)
            print("===========================")
            print("STRENGTH : SUPER STRONG\n")
            print(f"PASSWORD : {sup_strong()}")
            print("===========================")
            back = input("Back to Main Menue ? (y/n) : ")
            if back == 'n':
                exit()
                break

        case 5:
            print("\n=========CUSTOM PASSWORD=========")
            length = int(input("\nEnter Password Length: "))
            lower = input("Include lowercase letters ? (y/n): ").lower()
            upper = input("Include uppercase letters ? (y/n): ").lower()
            digits = input("Include Digits ? : ").lower()
            symb = input("Include Symbols ? : ").lower()
            print("\nGenerating password.......")
            time.sleep(2)
            print("===========================")
            print("STRENGTH : CUSTOM\n")
            print(f"PASSWORD : {custom(length, lower, upper, digits, symb)}")
            print("===========================")
            back = input("Back to Main Menue ? (y/n) : ")
            if back == 'n':
                exit()
                break

        case 6:
            exit()
            break