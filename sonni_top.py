from random import randint

a = int(input("Attention!\You have 3 chances\Enter the first digit\n>>> "))
b = int(input("Second digit\n>>> "))

number = randint(a,b)
attempts = 0

while attempts < 3:
    guess = int(input("Guess my number: "))
    if guess == number:
        print(f"Correct🎉 you found it in {attempts+1} attempts")
        break

    elif guess < number:
        print('⬆️ Larger number')
        
    else:
        print('⬇️ Smaller number')
    
    attempts+=1

else:
    print(f"😢 You lost. The secret number is {number}")