from main import dogs

dog = dogs("scopydoo", 14, True)
dog2 = dogs("Rex", 12, False)

print(f"---------{dog.name}--------")

print(dog.speak())
print(dog.sleep())
print(dog.a_live,"\n")
print(f"---------{dog2.name}--------")

print(dog2.speak())
print(dog2.sleep()+"\n")
