import random 
secret = random.randint(0, 50)
attempts = 5
while attempts > 0:
    userinput = int(input("Guess a number from 1 to 50 : "))
    
    if userinput == secret:
        print("You win! You guessed the number correctly!")
        break
    elif userinput < secret:
        print("You are cold")
        attempts = attempts - 1
    else:
        print("You are warm")
        attempts = attempts - 1
        
print(f"Game over! The number was {secret}!")   