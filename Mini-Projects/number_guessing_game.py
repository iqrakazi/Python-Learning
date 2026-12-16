import random
secret_number = random.randint(1,10)

while True:
    guess = int(input("Enter your guess number between 1 to 10: "))
    if (guess>=1 and guess<=10):
        if guess == secret_number:
            print("Correct! You win!")
            break
        elif guess > secret_number:
            print("Too high")
        else :
            print("Too low")