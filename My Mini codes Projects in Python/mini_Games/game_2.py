import time
import random


def timer():
    test = True
    while test:
        my_time = int(input('how many time would you playing this game : '))

        if my_time < 30:
            print('time in second and munimum time is 30 seconds ')
        elif my_time > 300:
            print('time in second and maximum time is 5 minuts ')
        else:
            test = False

    for i in range(my_time, -1, -1):
        time.sleep(1)

    print('time up')


"""
    for i in range(my_time, -1, -1):
        seconds = i % 60
        minutes = int(i / 60) % 60
        hours = int(i / 3600)
        print(f'{hours:02}:{minutes:02}:{seconds:02}')
        time.sleep(1)
    print('time up')
"""


def equations():
    list = ['+', '-', '*', '/', ]
    equation = str(random.randint(1, 100)) + ' ' + random.choice(list) + ' ' + \
        str(random.randint(1, 100)) + ' ' + random.choice(list) + ' ' + str(random.randint(1, 100))
    return equation


def main():

    print('**************************')
    timer()
    print('**************************')
