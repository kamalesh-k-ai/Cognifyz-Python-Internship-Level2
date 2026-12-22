import random
min_number = int(input("Enter the minimum number:"))
max_number = int(input("Enter the maximum number:"))
Secret_number = random.randint(min_number, max_number)
print("Welcome to the game")
print("Guess the number between min_number and max_number")
while True:
    guess = int(input("Enter your guess:"))
    if guess > Secret_number:
        print("too High, Try Again")
    elif guess < Secret_number:
        print("too Low, Try Again")
    else:
        print("Congratulation!, you guessed the correct number")
        break

