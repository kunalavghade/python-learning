"""
21_design_patterns.py

This file covers:
1. Singleton Pattern.
2. Factory Pattern.
3. Observer Pattern.
"""

# 1. Singleton Pattern
# Ensures a class has only one instance.

class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print("Creating the object")
            cls._instance = super(Singleton, cls).__new__(cls)
        return cls._instance

print("Singleton Pattern:")
s1 = Singleton()
s2 = Singleton()

print(f"s1 is s2: {s1 is s2}") # True


# 2. Factory Pattern
# Creates objects without specifying the exact class to create.

class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class AnimalFactory:
    def get_animal(self, animal_type):
        if animal_type == "dog":
            return Dog()
        elif animal_type == "cat":
            return Cat()
        return None

print("\nFactory Pattern:")
factory = AnimalFactory()
pet1 = factory.get_animal("dog")
print(f"Pet 1 says: {pet1.speak()}")


# 3. Observer Pattern
# Defines a one-to-many dependency between objects.

class Subject:
    def __init__(self):
        self._observers = []

    def attach(self, observer):
        self._observers.append(observer)

    def notify(self, message):
        for observer in self._observers:
            observer.update(message)

class Observer:
    def __init__(self, name):
        self.name = name

    def update(self, message):
        print(f"{self.name} received message: {message}")

print("\nObserver Pattern:")
subject = Subject()

obs1 = Observer("Observer 1")
obs2 = Observer("Observer 2")

subject.attach(obs1)
subject.attach(obs2)

subject.notify("Hello Observers!")

print("\n--- End of 21_design_patterns.py ---")
