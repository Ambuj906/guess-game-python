import random
number=random.randint(1,100)
guess=0
while guess!=number:
    user=int(input("enter your guess"))
    if user>number:
        print("high")
    elif user<number:
        print("low")
    else:
        print("correct guess",user)
        break