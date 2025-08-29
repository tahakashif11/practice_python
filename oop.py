class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.age} is barking at {self.name}")

class Bird(Animal):
    def __init__(self,voice,name,age):
        super().__init__(name,age),
        self.voice=voice
        

bird=Bird("chirp","Tweety",2)
bird.bark()

