import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
nuts = int(input(f"What do you choose? Type 0 for Rock, 1 for Paper, And 2 for Scissors!\n"))
if nuts == 0:
    print(rock)
elif nuts == 1:
    print(paper)
elif nuts == 2:
    print(scissors)
else:
    print("Please Type correct Input!")
print("Computer Choose: ")

compu = [rock, paper, scissors]
comp = random.randint(0,2)
nuut = (compu[comp])
print(nuut)

if nuts == 0 and comp == 2:
    print("you won")
elif nuts == 0 and comp == 1:
    print("you lost")
elif nuts == 0 and comp == 0:
    print("you tied")
elif nuts == 1 and comp == 1:
    print("you tied")
elif nuts == 1 and comp == 0:
    print("you won")
elif nuts == 1 and comp == 2:
    print("lost")
elif nuts == 2 and comp == 1:
    print("you won")
elif nuts == 2 and comp == 0:
    print("you lost")
elif nuts == 2 and comp == 2:
    print("you tied")
else:
    print("INVALID INPUT")