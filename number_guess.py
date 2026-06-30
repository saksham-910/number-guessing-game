print(""" 
        ________                              ___________.__              _______               ___.                 
 /  _____/ __ __   ____   ______ ______ \__    ___/|  |__   ____    \      \  __ __  _____\_ |__   ___________ 
/   \  ___|  |  \_/ __ \ /  ___//  ___/   |    |   |  |  \_/ __ \   /   |   \|  |  \/     \| __ \_/ __ \_  __ \
\    \_\  \  |  /\  ___/ \___ \ \___ \    |    |   |   Y  \  ___/  /    |    \  |  /  Y Y  \ \_\ \  ___/|  | \/
 \______  /____/  \___  >____  >____  >   |____|   |___|  /\___  > \____|__  /____/|__|_|  /___  /\___  >__|   
        \/            \/     \/     \/                  \/     \/          \/            \/    \/     \/        """)
      
print("Welcome to the number guessing game")
print("I'm thinking of a number between 1 and 100.")
d=input("Choose a difficulty. Type 'easy' or 'hard': ")
a=0
if d=="easy":
    a=10
elif d=="hard":
    a=5
else:
    print("Invalid")

import random
n=random.randint(1,100)
for i in range(0,a):
    print(f"You have {a} attempts remaining to guess the number.")
    g=int(input("Make a guess: "))
    if g<n:
        print("Too low.")
        a-=1
        if a==0:
            print(f"You've run out of guesses. The answer was {n}.")
    elif g>n:
        print("Too high.")
        a-=1
        if a==0:
            print(f"You've run out of guesses. The answer was {n}.")
    else:
        print(f"You got it! The answer was {n}.")