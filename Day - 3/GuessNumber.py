import random

secret = random.randint(1,10)

while True:
    num = int(input("Guess the number between 1 and 10:"))
    if num<secret:
        print("Too Low")
    elif num>secret:
        print("Too High")
    else:
        print("Congratulations! You Guessed It Right")
        break
    
