import random
print("Guess Number Game")
num=random.randint(1,100)
print(f"[DEBUG] The secret num is:{num}")
attempt=0
while True:
    guess=int(input("Enter a random number:"))
    attempt+=1
    if guess==num:
        print("Your guess is correct")
        print(f"Congrats!You guessed in {attempt} attempts")
        break
    elif guess<num:
        print("Too low!")
    else:
        print("Too high!")

    
