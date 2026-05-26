
name =input("Enter your name: ")
print("Welcome to the gun Roulette Game, " + name)
print("You have 6 chambers in the gun, and one of them is loaded with a bullet.")
print("You will take turns pulling the trigger. If you pull the trigger and the bullet is fired, you lose. If you pull the trigger and nothing happens, you win")

import random
import time
Chambers = [0, 0, 0, 0, 0, 0] 
bullet_position = random.randint(0, 5)
Chambers[bullet_position] = 1 ##Load the bullet into a random chamber

current_chamber = 0 ##initialise the chamber rounds
while True:
    time.sleep(2)  # Add a delay for dramatic effect
    if Chambers[current_chamber] == 1:
        print("Bang! "+ name +"  shot!" )
        break
    else:
     print("Lucky " + name + " you are safe for now.")
     current_chamber += 1
    if current_chamber >= 6:
        print("Congratulations " + name + " you have survived all 6 chambers!")
        break
    
    choice = input("Do you want to pull the trigger? (y/n): ")
    if choice.lower() != "y":
        print("You have chosen to stop playing. Goodbye, " + name + "!")
        break
