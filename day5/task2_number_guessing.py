import random
secret_number = random.randint(1, 20)
print("Welcome to the number guessing game! I have picked a number between 1 to 20.")

while True:
    guess = int(input("Enter your guess:"))

    if guess > secret_number:
        print("Too High")
    elif guess < secret_number:
            print("Too Low")
    else:
          print("Correct!")
    break