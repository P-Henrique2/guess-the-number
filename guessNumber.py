import random

attempts = 5
victory_number = random.randint(1, 20)

while attempts > 0:
    player_number = input("Guess a number: ")
    try:
        player_number = int(player_number) 
    except:
        print("Only numbers!")
        continue
    if player_number < 1 or player_number > 20:
        print("Invalid number!")
        continue

    if player_number == victory_number:
        print("Win!")
        break
    elif player_number < victory_number:
        print("Too low!")
        attempts = attempts - 1
        print(f"{attempts}/5 attempts remaining.")
    elif player_number > victory_number:
        print("Too high!")
        attempts = attempts - 1
        print(f"{attempts}/5 attempts remaining.")
        
if attempts < 1: 
    print("Lose!")