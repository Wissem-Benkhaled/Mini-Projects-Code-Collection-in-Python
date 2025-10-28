# project 1 ( rectangle erea calc ):
"""
length=float(input('what is the length of the rectangle : '))
width=float(input('what is the width of the rectangle : '))

A=length*width
print(f'the rectangle erea is {A} cm²')

"""

# project 2 (Shopping Cart Program)
"""
item=str(input('what item would you like to buy ?: '))
price=float(input('what is the price ?: '))
quantite=int(input('how many wold you like: '))

total=price*quantite
print(f'You have bought {item} x {quantite} /s ')
print(f'Your total is :${total}')
"""

# project 4 math:
# 1:
'''
from math import *
radius=float(input('enter the radius of a Circle ? : '))
C=2*pi*radius
print(f'the Circumference is {round(C ,2)} cm²')

'''
# 2:
"""
radius=float(input('enter the radius of a Circle ? : '))
A=pi*pow(radius,2)
print(f'the cercle area is {round(A ,2)} cm² ')

"""
'''
a=float(input('enter side A: '))
b=float(input('enter side B: '))

c=sqrt((a*a)+(b*b))

print(f'side C : {c}')

'''

# project 5 (temparature):
"""
unit=input("is this temparature in celsius or fahreheit (C/F) : ")
temp=float(input('entre the tempearture : '))

if(unit =='C'):
    temp=round(((temp*9)/5)+32,1)
    print(f'the temperature in Farhrenheit is : {temp} °F')

elif(unit=='F'):
    temp=round(((temp-32)*(5/9)),1)
    print(f'the temperature in Celesius is : {temp} °C')
else:
    print(f'{unit} is an invalid unit of measurement ')
"""
'''
num=-5
print('positive' if num>0 else 'negative')
'''

# project 6:
'''
test = True
user = ''
while test:
    test = False
    user = input('Enter a username: ')
    if ( (len(user) > 12) or (' ' in user) or (user.isdigit())):
        print("Invalid username. Please try again.")
        test = True
    else:
        print(f'welcome {user} !!!')
        test = False
'''

'''
x=3.125468
y=-3.125468
print(f"the price = ${x:+10.2f}|")
print(f"the price = ${y:+10.2f}|")

'''

# project 7 (menu of restorant):
'''
menu={
    'gazouz':1.99,
    'sandwich':5.99,
    'popcorn':3.99,
    'fruit':4.00,
    'mlawi':3.5
}
cart=[]
total=0
print('-------< menu >-------')
for key,value in menu.items():
    print(f'| {key:10} : ${value:.2f} |')

print('----------------------')

while True:
    food=str(input('enter the item of food (press q to quit) :'))
    if(food.lower()=='q'):
        break
    elif menu.get(food) is not None:
        cart.append(food)
    else:
        print(f'this item ( {food} ) is not exists ')

print('----------------------')

print('-------< order >------')
for food in cart:
    total+=menu.get(food)
    print(food,end=' // ')

print(f'the total is {total:.2f}')
print('----------------------')
'''
# project 8:
'''
from random import *
guest=randint(1,100)
print(guest)
score=0

while True:
    score+=1
    answer=int(input('choise one number between 1 and 100 : '))
    if(answer == guest):
        print(f'Great You Win (with score : {score}) !!!!')   
        break  
    elif (answer > guest):
        print('this number is bigger then')   
    elif (answer < guest):
        print('this number is lower then')   
    else:
        print('this number is between 1 and 1000') 

'''
# project  9:
"""from code import *
happy_birthday()"""

# projet 10 (chiffre , dechiffre):
"""
import random
import string
char = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(char)
keys = chars.copy()
random.shuffle(keys)

# print(f" chars : {chars}")
# print(f"keys : {keys}")

# chiffre :
world = str(input("enter the world to encrypt : "))
print(f"original world : {world}")
crypto = ""
for letter in world:
    index = chars.index(letter)
    crypto += keys[index]

print(f"encrypted world : {crypto}")
# dechiffre :
cryp = str(input("enter the world to decrypte : "))
print(f"original world : {cryp}")
incryp = ""
for letter in cryp:
    index = keys.index(letter)
    incryp += chars[index]


print(f"dechiffre world : {incryp}")
"""
