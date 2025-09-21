import random

# Write code below

# title screen
print('===============================')
print('   ROCK - PAPER - SCISSORS ')
print('===============================') 
# rules
print('1 is \'✊\' (Rock).')
print('2 is \'✋\' (Paper)')
print('3 is \'✌️\' (Scissors)')

# ===============================================

# player setup
player = int(input("Pick a number: "))

if player == 1:
    print('You chose: ✊')
elif player == 2:
    print('You chose: ✋')
elif player == 3:
    print('You chose: ✌️')
else:
    print(' --------- ERROR -----------')
    print('Please choose between 1 and 3')
    print(' ---------------------------')
    
# ===================================================
    
# computer setup
computer = random.randint(1, 3)

if computer == 1:
    print('CPU chose: ✊')
elif computer == 2:
    print('CPU chose: ✋')
elif computer == 3:
    print('CPU chose: ✌️')

# ====================================================

# match up
if player == computer:
    print("It's a tie!")
elif (player == 1 and computer == 3) or (player == 3 and computer == 2) or (player == 3 and computer == 2):
    print("The Player won!")
elif (player == 2 and computer == 3) or (computer == 2 and player == 1) or (computer == 1 and player == 3):
    print("The CPU won!")
