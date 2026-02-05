import random
random_number = random.randint(1, 10)

while True:
    try:
        user_guess = int(input("Try to guess a number between 1 and 10 here: "))
        if user_guess == random_number:
            print("Nice! You've guessed the number.")
            break
        if user_guess < random_number:
            print("That's a bit lower, you can try again with higher number.")
        else:
            print("That's a bit higher, you can try again with lower number.")
    except ValueError:
        print("Please enter again with a valid integer.")