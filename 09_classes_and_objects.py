"""
09_classes_and_objects.py

This file covers:
1. Defining a Class.
2. The __init__ method (Constructor).
3. The 'self' parameter.
4. Creating Objects (Instances).
5. Instance Methods.
"""

# 1. Defining a Class
# A class is a blueprint for creating objects.

class Dog:
    # Class Attribute (shared by all instances)
    species = "Canis familiaris"

    # 2. The __init__ method
    # Initializes the object's state.
    def __init__(self, name, age):
        # 3. The 'self' parameter
        # Refers to the current instance of the class.
        self.name = name  # Instance Attribute
        self.age = age    # Instance Attribute

    # 5. Instance Methods
    # Functions defined inside a class that operate on the instance.
    def description(self):
        return f"{self.name} is {self.age} years old."

    def speak(self, sound):
        return f"{self.name} says {sound}"


# 4. Creating Objects
# Instantiate the class to create objects.

buddy = Dog("Buddy", 9)
miles = Dog("Miles", 4)

print(f"Object 1: {buddy.name}, Age: {buddy.age}")
print(f"Object 2: {miles.name}, Age: {miles.age}")

# Accessing Class Attributes
print(f"Species: {buddy.species}")


# Using Instance Methods
print(buddy.description())
print(miles.speak("Woof Woof"))

# Modifying Attributes
buddy.age = 10
print(f"Buddy is now {buddy.age}")

print("\n--- End of 09_classes_and_objects.py ---")
