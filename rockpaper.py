import random
def play():
    user=input("What's your Choice Rock[R]/Paper[P]/Scissors[S]").lower()
    comp=random.choice(['r','p','s'])
    if user==comp:
        print("Tie")
    elif iswin(user,comp):
        print("Victory!")
    else:
        print("Gpt WINSs!")

def iswin(player,opponent):
    if (player=="r" and opponent=="s") or (player=="s" and opponent=="p") or (player=="p" and opponent=="r"):
        return True

print(play())
