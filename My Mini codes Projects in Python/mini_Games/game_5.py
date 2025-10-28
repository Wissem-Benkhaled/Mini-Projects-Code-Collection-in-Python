# project 9 (mini games):
from random import choice

while True:

    choices = ('paiper', 'rock', 'scissors')
    computer = choice(choices)
    person = str(input("enter your choise('paiper','rock','scissors' ) : "))
    print("\n")
    if not(person in ('paiper', 'rock', 'scissors')):
        print('\n-------- your choices is not correct try agin !!!-------- ')

    elif(computer == person):
        print(f'You : {person} VS Computer : {computer}')
        print("\n-------- It's draw !!! --------\n")

    elif ((computer == 'paiper') and (person == 'rock')) or ((computer == 'rock')
                                                             and (person == 'scissors')) or ((computer == 'scissors')
                                                                                             and (person == 'paiper')):
        print(f'You : {person} VS Computer : {computer}')
        print("\n-------- The Programme is the Winner  !!! --------\n")
        break

    else:
        print(f'You : {person} VS Computer : {computer}')
        print("\n-------- You are the Winner  !!! --------\n")
        break
