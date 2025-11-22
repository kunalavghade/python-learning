"""
19_metaclasses.py

This file covers:
1. What is a Metaclass? (Classes of classes).
2. The 'type' metaclass.
3. Creating custom Metaclasses.
"""

# 1. What is a Metaclass?
# In Python, everything is an object, including classes.
# A metaclass is the class that creates a class.
# By default, the metaclass is 'type'.

class MyClass:
    pass

print(f"Type of MyClass instance: {type(MyClass())}")
print(f"Type of MyClass itself: {type(MyClass)}")


# 2. The 'type' metaclass
# You can create classes dynamically using type().
# Syntax: type(name, bases, dict)

def say_hello(self):
    print("Hello!")

# Creating a class named 'DynamicClass' with no base classes and one method
DynamicClass = type('DynamicClass', (), {'say_hello': say_hello})

obj = DynamicClass()
obj.say_hello()


# 3. Creating Custom Metaclasses
# Useful for enforcing rules on class creation (e.g., ensuring method names).

class Meta(type):
    # __new__ is called before __init__
    def __new__(cls, name, bases, dct):
        print(f"Creating class {name}")
        
        # Enforce that all attribute names are lowercase
        for attribute_name, attribute_value in dct.items():
            if attribute_name.startswith("__"):
                continue
            if not attribute_name.islower():
                raise TypeError(f"Attribute {attribute_name} must be lowercase")
        
        return super().__new__(cls, name, bases, dct)

print("\nDefining class with custom metaclass:")
try:
    class MyCheckClass(metaclass=Meta):
        x = 1
        y = 2
        # Z = 3 # This would raise TypeError
    print("Class created successfully.")
except TypeError as e:
    print(f"Class creation failed: {e}")

print("\n--- End of 19_metaclasses.py ---")
