import random
Secret_number = random.randint(1, 100)
print("Welcome to the game")
print("Guess the number between 1 and 100")
while True:
    guess = int(input("Enter your guess:"))
    if guess > Secret_number:
        print("Too High, Try Again")
    elif guess < Secret_number:
        print("Too Low, Try Again")
    else:
        print("Congratulations! You guessed the correct number")
        break