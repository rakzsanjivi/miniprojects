import random
#Guess a Random number
#1.User guessing the number
def guess(x):
    num=random.randint(1,x)
    guess=0
    while guess != num:
        guess=int(input(f"guess num btw 1 and {x}:"))
        if guess > num:
            print("YOur guesss id too high!")
        elif guess < num:
            print("Your guess is low!!")
    print(f"Huraay you found the numm {num}")


#2.Computer is Guessing the Number

def cguess(x):
    low=1
    high=x
    feedback=""
    while feedback!="c":
        if low!=high:
            gess=random.randint(low,high)
        else:
            gess=low
        feedback=input(f"Is{gess} is too high[H]/too low[L]/correct[C]:").lower()
        if feedback=="h":
            high=gess-1
        elif feedback=="l":
            low=gess+1
    print(f"the suess is correct{gess}")
cguess(100)