import random
import string
from email.base64mime import header_length

from words import words
from hungdict import hangdict

def validwords(words):
    word=random.choice(words)
    while '-' in word or ' ' in word:
        word = random.choice(words)
    return word.upper()

def hangmun():
    word=validwords(words)
    wordl= set(word)                    # letters in the word
    alpa= set(string.ascii_uppercase)
    usedl=set()                         # what the user guessed
    lives=7
    #getting user input

    while len(wordl) >0 and lives >0:
        print("You have",lives,"used thes letters:",' '.join(usedl))
        wordlit=[letter if letter in usedl else '-' for letter in word]
        print(hangdict[lives])
        print("Current word",' '.join(wordlit))

        user = input("Guess the Letter:").upper()
        if user in alpa - usedl:
            usedl.add(user)
            if user in wordl:
                wordl.remove(user)
            else:
                lives=lives-1
                print("Letter not in the word")
        elif user in usedl:
            print("You have already guessed the letter:")
        else:
            print("Invalid Letter!!")

    if lives == 0:
        print('You died, sorry. The word was', word)
    else:
        print('YAY! You guessed the word', word, '!!')
hangmun()