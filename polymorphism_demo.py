class Animal:
    def speak(self):
        print("Some generic animal sound")

class Dog(Animal):
    def speak(self):  # overrides parent method
        print("Woof! Woof!")

class Cat(Animal):
    def speak(self):  # overrides parent method
        print("Meow!")

# Polymorphism in action
animals = [Dog(), Cat(), Animal()]

for a in animals:
    a.speak()
