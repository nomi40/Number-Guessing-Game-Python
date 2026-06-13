import random

random_number = random.randint(1,100)
max_tries = 10

print(f"\n{'='*40}")
print("     NUMBER GUESSING GAME    ")
print(f"{'='*40}")
print("Guess the number from 1 to 100")
print(f"You have {max_tries} Chances\n")

for attempt in range(1,max_tries+1):
    remaining = max_tries - attempt
    print(f"[Attempt {attempt}/{max_tries}] - {remaining} remaining")
    try:
        guess = int(input("Enter your guess :"))
    except ValueError:
        print("Please enter a valid Number!")
        continue
    if(guess == random_number):
        print(f"\nCorrect! The number was {random_number}")
        print(f"You Won in {attempt} attempts\n")
        break

    diff = abs(guess-random_number)
    hint = "Very Close!" if diff <= 5 else "Close" if diff <=15 else "Far off"
    direction = "Go higher" if guess < random_number else "GO lower"
    print(f"Wrong ! - {direction} - {hint}\n")

else:
    print(f"\nOut of Chances! The actual number was {random_number} .")
    print("Better luck next time!\n")
