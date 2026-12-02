class Animal:
    def __init__(self,name):
        self.name = name 
    def speak(self):
        return f"{self.name} make a sound ."
class Dog(Animal):
    def speak(self):
        return f"{self.name} say: Woof!"
class Cat(Animal):
    def speak(self):
        return f"{self.name} say : Meow !"

animals = [Dog("Buddy"),Cat("Whisker")]

for animal in animals:
    print(animal.speak())