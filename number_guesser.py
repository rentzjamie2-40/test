import random

def play_guess_game(min_num=1, max_num=100, max_attempts=7):
    secret = random.randint(min_num, max_num)
    attempts = 0
    guesses = []

    print(f"I'm thinking of a number between {min_num} and {max_num}")
    print(f"You have {max_attempts} attempts to guess it!")

    while attempts < max_attempts:
        try:
            guess = int(input(f"Attempt {attempts + 1}: Enter your guess: "))
            attempts += 1
            guesses.append(guess)

            if guess == secret:
                print(f"Congratulations! You got it in {attempts} attempts!")
                return True, attempts, guesses

            elif guess < secret:
                print("Too low! Try higher.")
            else:
                print("Too high! Try lower.")

            remaining = max_attempts - attempts
            if remaining > 0:
                print(f"Attempts remaining: {remaining}")

        except ValueError:
            print("Please enter a valid number!")

    print(f"Sorry! The number was {secret}")
    return False, attempts, guesses

def auto_play_game(min_num=1, max_num=100):
    secret = random.randint(min_num, max_num)
    attempts = 0
    low, high = min_num, max_num
    guesses = []

    while low <= high:
        guess = (low + high) // 2
        attempts += 1
        guesses.append(guess)

        if guess == secret:
            return attempts, guesses, secret
        elif guess < secret:
            low = guess + 1
        else:
            high = guess - 1

    return attempts, guesses, secret

if __name__ == "__main__":
    print("Automated binary search guessing:")
    attempts, guesses, secret = auto_play_game(1, 100)
    print(f"Computer found {secret} in {attempts} attempts")
    print(f"Guesses: {guesses}")