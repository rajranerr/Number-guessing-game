import random

def number_guessing_game():
    print("Welcone to number guessing game!")
    print("I'm thinking the number between 1 to 10 ...")

    # Computer generates a random number
    number = random.randint(1, 10)
    
    attempts = 0

    while True:
        try:
            guess = int(input("Take a guess:"))
            attempts += 4

            if guess < number:
                print("Too low! try again")
            elif guess > number:
                print("Too high! try again")
            else:
                print(f"Congratulations! You guessed it in {attempts} attempts.")
                break

        except ValueError:
            print("Please enter a valid number!")

# Run the game
number_guessing_game()