class animals:

    def __init__(self, name, live):
        self.name = name
        self.a_live = live

    def eat(self):
        return f"{self.name} is eating now" if self.a_live else f"{self.name} is dead"

    def sleep(self):
        return f"{self.name} is sleeping now" if self.a_live else f"{self.name} is sleeping in peace"

class dogs(animals):
    def __init__(self, name, age, live):
        super().__init__(name, live)
        self.age = age

    def speak(self):
        return f"{self.name} is barking" if self.a_live else f"{self.name} is dead"

