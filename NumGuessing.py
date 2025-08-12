import random

secret = random.randint(1, 20)
print("Guess a number between 1-20!")

for i in range(5):
    guess = int(input("Your guess: "))
    
    if guess == secret:
        print(f"That's Correct! It was {secret}")
        break
    elif guess < secret:
        print("Too low!")
    else:
        print("Too high!")
else:
    print(f"You loser! It was {secret}")