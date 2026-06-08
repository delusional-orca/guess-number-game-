import random

num = random.randint(1, 100)

print("Guess the number!")
print("Its somewhere between 1 and 100")

tries = 7
count = 0

while count < tries:
    print("\nYou have", tries - count, "guesses left")

    guess = input("Enter a number: ")

    try:
        guess = int(guess)
    except:
        print("Thats not a number")
        continue

    count += 1

    if guess == num:
        print("Nice! You got it in", count, "tries")
        break

    if guess < num:
        print("Too low")
    else:
        print("Too high")

if guess != num:
    print("\nOut of guesses")
    print("The number was", num)