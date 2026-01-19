import random

CHOICES = {'r': 'Rock', 'p': 'Paper', 's': 'Scissors'}

def getplayerchoice():
    while True:
        cho = input("Choose (R)ock, (P)aper, (S)cissors: ").lower()
        if cho in CHOICES:
            return cho
        print("Invalid choice! Try again.\n")

def getcomputerchoice():
    return random.choice(list(CHOICES.keys()))

def isdraw(pl, co):
    return pl == co

def printwinner(pl, co):
    if (pl == 'r' and co == 's') or \
       (pl == 's' and co == 'p') or \
       (pl == 'p' and co == 'r'):
        print("Player Wins!")
    else:
        print("Computer Wins!")

def playgame():
    while True:
        pl = getplayerchoice()
        
        co = getcomputerchoice()

        print(f"\nPlayer picked: {CHOICES[pl]}")
        print(f"Computer picked: {CHOICES[co]}")

        if isdraw(pl, co):
            print("It's a Draw!")
        else:
            printwinner(pl, co)

        ag = input("\nPlay again? (y/n): ").lower()
        if ag != 'y':
            print("Thanks for playing")
            break

if __name__ == "__main__":
    playgame()