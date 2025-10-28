def hello(name,gender):
    # if(gender.lower() =='f'):
    #     print(f'Hello Mrs. {name} 👋')
    # else:
    #     print(f'Hello Mr. {name} 👋')
    return f'Hello Mrs. {name} 👋'if(gender.lower() =='f')else f'Hello Mr. {name} 👋'

def get_name():
    while True :
        name=str(input('what\'s your name : '))
        if (len(name)<3 and (name.isdigit())):
            print(f'this name ({name}) is invalid :( ')
        else:
            break
    return name

def get_age():
    age=0
    while True :
        age=str(input('how old are you  : '))
        if( (len(age)<=0 or len(age)>100) and not(age.isdigit())):
            print(f'this age ({age}) is invalid :( ')
        else:
            return age
    

def get_gender():
    while True:
        gender=str(input("What is your gender(M / F) ?"))
        if(gender.lower() =='m' or gender.lower() =='f'):
            break
    return gender

def happy_birthday():
    name=get_name()
    age=get_age()
    gender=get_gender()
    print()
    print('-------------------------------')
    print(hello(name,gender))
    print(f'your age now {age} years old')
    print(f'happy borthday to you 🎉')
    print('-------------------------------')
happy_birthday()
