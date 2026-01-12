import random


def play_game():
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    # The computer picks a random number
    secret_number = random.randint(1, 10)
    attempts = 0
    guessed_correctly = False

    # The game loop
    while not guessed_correctly:
        try:
            # Get user input and convert to integer
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"🎉 Correct! It took you {attempts} attempts.")
                guessed_correctly = True

        except ValueError:
            print("Invalid input. Please enter a whole number.")


if __name__ == "__main__":
    play_game()