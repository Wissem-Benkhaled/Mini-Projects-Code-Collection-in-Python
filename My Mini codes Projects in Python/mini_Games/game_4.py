# project  12 (solt machin):
from random import choice
'''
#method 1:
def spin_row():
    spin=['🍒','🍉','🍋','🔔','⭐']
    choices=[]
    for i in range(3):
        choices.append(choice(spin))
    return choices
'''


# method 2:
def spin_row():
    spin = [ '⭐']
    return[choice(spin) for _ in range(3)]


def print_row(row):
    print('***************************')
    print(" | ".join(row))
    print('***************************')


"""///////////////////////////////////////"""


def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return bet * 3
        elif row[0] == '🍉':
            return bet * 4
        elif row[0] == '🍋':
            return bet * 5
        elif row[0] == '🔔':
            return bet * 10
        elif row[0] == '⭐':
            return bet * 20
    return 0


def main():
    balence = 100
    play_agin = 'Y'
    print('***************************')
    print('welcome to solt machin game')
    print(" Symbols: 🍒 🍉 🍋 🔔 ⭐ ")
    print('***************************')
    while balence > 0 and play_agin.lower() == 'y':
        print(f'Current balence : ${balence}')
        bet = input('entrer your bet : $')
        if not bet.isdigit():
            print('our bet is invalide (try agin with number) 😟!!!')
            continue
        bet = int(bet)

        if bet > balence:
            print('our bet is invalide (check your balence) 😟!!!')
            continue

        if bet <= 0:
            print('our bet is invalide (bet is positive number) 😟!!!')
            continue
        balence -= bet
        row = spin_row()
        print('Spanning ....\n')
        print_row(row)
        payout = get_payout(row, bet)
        if(payout > 0):
            print(f'You win :${payout}')
        else:
            print(f'You lose this round:${bet}')

        balence += payout
        play_agin = input('do you play agin ?(Y/N) : ')
    print('***************************')
    print(f"Game over !! Your final balence is ${balence}")
    print('***************************')


main()
