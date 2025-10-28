from random import randint

# project 10 :
# print('\u250c \u2500 \u2510 \u25cf \u2502 \u2518 \u2514'):

" ┌ ─ ┐ ● │ ┘ └ "
"┌────────┐"
"│        │"
"│        │"
"│        │"
"└────────┘"

dice_art = {
    1: (
        "┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘"
    ),
    2: ("┌─────────┐",
        "│ ●       │",
        "│         │",
        "│       ● │",
        "└─────────┘"
        ),
    3: ("┌─────────┐",
        "│ ●       │",
        "│    ●    │",
        "│       ● │",
        "└─────────┘"
        ),
    4: ("┌─────────┐",
        "│ ●     ● │",
        "│         │",
        "│ ●     ● │",
        "└─────────┘"
        ),
    5: ("┌─────────┐",
        "│ ●     ● │",
        "│    ●    │",
        "│ ●     ● │",
        "└─────────┘"
        ),
    6: ("┌─────────┐",
        "│ ●     ● │",
        "│ ●     ● │",
        "│ ●     ● │",
        "└─────────┘"
        )
}

dice = []
total = 0
nb_dice = int(input('how many dice ?:'))
for die in range(nb_dice):
    dice.append(randint(1, 6))

# for i in range(nb_dice):
#    for line in dice_art.get(dice[i]):
#        print(line)

for row in range(5):
    for column in dice:
        print(dice_art.get(column)[row], end='')
    print()

for die in dice:
    print(dice)
    total += die

print('total: ', total)
