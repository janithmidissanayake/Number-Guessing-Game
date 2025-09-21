import random

def guess_the_number():
    number_to_guess = random.randint(1, 100)

    print("Welcome to 'Guess the Number'!")
    print("You have {chances} chances to guess the number between 1 and")

    attempt = 0

    # while(attempt < chances):
    for i in range(chances):
        try:
            guess = int(input("Enter your guess: "))
            attempt += 1

            if guess < 1 or guess > 100:
                print("Please guess a number between 1 and 100.")
                continue
            if guess < number_to_guess:
                print("Too Low!")
            elif guess > number_to_guess:
                print("Too High!")
            else:
                print(f"Congratulations! You've guessed the number {number_to_guess} in {attempt} attempts.")
                break

        except ValueError:
            print("Invalid input. Please enter a valid number.")
       

    # attempts = 0

    # print("Welcome to 'Guess the Number'!")
    # print(f"You have {chances} chances to guess the number between 1 and 100.")

    # while attempts < chances:
    #     try:
    #         guess = int(input("Enter your guess: "))
    #         attempts += 1

    #         if guess < 1 or guess > 100:
    #             print("Please guess a number between 1 and 100.")
    #             continue

    #         if guess < number_to_guess:
    #             print("Too low!")
    #         elif guess > number_to_guess:
    #             print("Too high!")
    #         else:
    #             print(f"Congratulations! You've guessed the number {number_to_guess} in {attempts} attempts.")
    #             break
    #     except ValueError:
    #         print("Invalid input. Please enter a valid number.")

    # if attempts == chances and guess != number_to_guess:
    #     print(f"Sorry, you've used all your chances. The number was {number_to_guess}.")