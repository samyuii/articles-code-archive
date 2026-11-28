import random

secret = random.randint(1, 1_000_000)
guesses = 0
print("I'm thinking of a whole number from 1 to 1,000,000.")

while True:
    guess = int(input("Your guess: "))
    guesses += 1
    if guess < secret:
        print("Higher")
    elif guess > secret:
        print("Lower")
    else:
        print(f"Correct, in {guesses} guesses.")
        break
