import random

computer = random.choice([-1,0,1]);

youstr = input("Enter your choice: ");
youdict = {"s":1,"w":-1,"g":0};
reversedict = {1:"Snake",-1:"Water",0:"Gun"};

you = youdict[youstr];

# By now we have 2 numbers (variables), you and computer

print(f"You choose {reversedict[you]}\nComputer choose {reversedict[computer]}");

if(computer==you):
    print("Its a Draw.");
else:
    if(computer == -1 and you == 1): # (computer - snake = -2)
        print("You Win!");
    elif(computer == -1 and you == 0): # (computer - snake = -1)
        print("You Lose!");
    elif(computer == 1 and you == 0): # (computer - snake = 1)
        print("You Win!");
    elif(computer == 1 and you == -1): # (computer - snake = 2)
        print("You Lose!");
    elif(computer == 0 and you == -1): # (computer - snake = 1)
        print("You Win!");
    elif(computer == 0 and you == 1): # (computer - snake = -1)
        print("You Lose!");
    else:
        print("Something went wrong!");