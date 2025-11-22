"""
11_encapsulation_and_abstraction.py

This file covers:
1. Encapsulation (Private and Protected members).
2. Getters and Setters.
3. Abstraction (Abstract Base Classes).
"""

# 1. Encapsulation
# Restricting access to methods and variables.

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner       # Public attribute
        self._account_type = "Savings" # Protected (convention only)
        self.__balance = balance # Private (name mangled)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}")

    # 2. Getters and Setters
    # Controlled access to private variables.
    def get_balance(self):
        return self.__balance

    def set_balance(self, amount):
        # Add validation logic here
        if amount >= 0:
            self.__balance = amount
        else:
            print("Balance cannot be negative!")

account = BankAccount("Alice", 1000)

print(f"Owner: {account.owner}")
print(f"Account Type: {account._account_type}") # Accessible, but discouraged

# print(account.__balance) # This would raise an AttributeError
print(f"Balance: {account.get_balance()}") # Access via getter

account.deposit(500)
print(f"New Balance: {account.get_balance()}")


# 3. Abstraction
# Hiding complex implementation details and showing only necessary features.
# Using Abstract Base Classes (ABC).

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

# shape = Shape() # Error: Cannot instantiate abstract class
rect = Rectangle(5, 10)
print(f"\nRectangle Area: {rect.area()}")
print(f"Rectangle Perimeter: {rect.perimeter()}")

print("\n--- End of 11_encapsulation_and_abstraction.py ---")
