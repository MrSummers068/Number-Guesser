import random
numbers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
def number_guess():
    number = random.randint(1,20)
    ask = int(input("Guess a number 1-20: "))
    if ask == number:
        print("The number was, ", number)
        print("You guessed right!")
    else:
        print("You guessed wrong!")
        print("The number was, ", number)
        if ask > number:
            off = ask - number
            print("You guessed", off,"Higher!")
        if ask < number:
            close = number - ask
            print("You were,", close, "Away")
    again = input("Do you want to play again? (y/n): ").lower()
    if again == "y":
        number_guess()
number_guess()

