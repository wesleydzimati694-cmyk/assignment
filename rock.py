import random

choices = ['rock', 'paper', 'scissors']
computer = random.choices(choices)

user = input("enter rock,paper,or scissors: ").lower ()
print(f"computer choose:{computer}")
if user ==computer:
    print("draw")
elif (user== 'rock' and computer == 'scissors')or\
     (user=='paper' and computer== 'rock')or \
     (user=='scissors' and computer== 'paper'):
      print("you win!")
else:
     print("computer win!")