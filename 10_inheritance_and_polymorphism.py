"""
10_inheritance_and_polymorphism.py

This file covers:
1. Inheritance (Parent and Child classes).
2. Overriding methods.
3. The super() function.
4. Polymorphism.
"""

# 1. Inheritance
# Child classes inherit attributes and methods from the Parent class.

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        pass # Abstract method, defined in child classes

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"


# 2. Overriding Methods
# Child classes can provide their own implementation of parent methods.

d = Dog("Buddy")
c = Cat("Whiskers")

print(f"{d.name} says {d.speak()}")
print(f"{c.name} says {c.speak()}")


# 3. The super() function
# Allows calling methods from the parent class.

class Bird(Animal):
    def __init__(self, name, can_fly):
        # Call the parent's __init__
        super().__init__(name)
        self.can_fly = can_fly

    def speak(self):
        return "Chirp!"

b = Bird("Tweety", True)
print(f"{b.name} can fly: {b.can_fly}")


# 4. Polymorphism
# Different classes can be treated as instances of the same general class
# through a common interface.

animals = [Dog("Rover"), Cat("Kitty"), Bird("Polly", True)]

print("\nPolymorphism in action:")
for animal in animals:
    # We can call speak() on any Animal, regardless of specific type
    print(f"{animal.name}: {animal.speak()}")

print("\n--- End of 10_inheritance_and_polymorphism.py ---")
