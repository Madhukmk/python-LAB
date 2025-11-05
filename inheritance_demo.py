# Parent class
class Animal:
    species = "Animal"

    def eat(self):
        print(f"{self.species} can eat")

# Child class (inherits from Animal)
class Dog(Animal):
    breed = ""

    def bark(self):
        print("Woof! Woof!")

animal = Animal()
dog = Dog()

# Assign values directly
dog.species = "Dog"
dog.breed = "Labrador"

# Call parent class method
animal.eat()   # From Animal
dog.eat()      # From Animal

# Call child class method
dog.bark()     # From Dog
