import random
def guess(x):
    low=1
    high=x
    computer_guess=random.randint(low, high)
    Secret_number=int(input("Enter the secret number:"))
    while Secret_number != computer_guess:
        computer_guess=random.randint(low, high)
        print(computer_guess)
        hi=input(f"Is the guess too high(H),too low(l),or correct(c)").lower()
        if(hi=="h"):
            high=computer_guess-1
        elif(hi=="l"):
            low=computer_guess+1
        elif(hi=="c"):
            print(f"The guess is right{Secret_number}")
    print("The computer guessed it right")
guess(10)