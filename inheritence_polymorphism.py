# inheritance_polymorphism.py

class Animal:
    def sound(self):
        print("Animals make different sounds")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

# Polymorphism
animals = [Dog(), Cat()]

for animal in animals:
    animal.sound()
