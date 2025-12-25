import random

secret_number = random.randint(1, 20)

print("=== WELCOME TO GUESS THE NUMBER GAMES ===")
print("*Guess the number between 1-20 with 7 attempt, otherwise you'll be failed ! \n")

def main():

    lives = 7

    while True:
        guess = int(input("Enter your guess : "))

        if guess != secret_number:
            lives -= 1

        while guess != secret_number:

            if guess < secret_number:
                print("Too Low, you have", lives, "lives remaining \n")
                break

            elif guess > secret_number:
                print("Too High, you have", lives, "lives remaining \n")
                break

        if lives == 0:
            print ("You Lose -_-")
            break

        if guess == secret_number:
            print("You guessed correct ^_^")
            print("Remaining lives :", lives)
            break

main()