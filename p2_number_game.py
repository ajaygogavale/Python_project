# Number Game

import random 

print(" Welcome to the Guess the Number Game!")
print("I'm thinking of a number between 1 and 100.")

# step 1 - generate random number
secret_num=random.randint(1,100)

# step 2 - track attempts
attempts = 0

#step 3 - loop until user guesses correctly
while True:
    guess=int(input("Enter your guess: "))
    attempts=attempts+1

    if guess==secret_num:
        print(f"Correct! You guessed the number in {attempts} attempts")
        break
    elif guess<secret_num:
         print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    

