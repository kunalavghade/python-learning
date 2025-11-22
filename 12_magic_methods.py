"""
12_magic_methods.py

This file covers:
1. What are Magic Methods? (Double Underscore methods).
2. Common magic methods: __str__, __repr__, __len__, __add__.
"""

# 1. Magic Methods
# Special methods that start and end with double underscores.
# They allow instances of your classes to behave like built-in types.

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # 2. Common Magic Methods

    # __str__: String representation for end-users (used by print())
    def __str__(self):
        return f"Vector({self.x}, {self.y})"

    # __repr__: String representation for developers (debugging)
    def __repr__(self):
        return f"Vector(x={self.x}, y={self.y})"

    # __len__: Called by len()
    # (Vectors don't usually have length like lists, but for demo purposes)
    def __len__(self):
        return int((self.x**2 + self.y**2) ** 0.5) # Magnitude as int

    # __add__: Called by + operator
    def __add__(self, other):
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        return NotImplemented

v1 = Vector(2, 3)
v2 = Vector(4, 5)

print(f"v1: {v1}") # Uses __str__
print(f"v2: {v2}")

v3 = v1 + v2       # Uses __add__
print(f"v1 + v2 = {v3}")

print(f"Magnitude of v1 (approx): {len(v1)}") # Uses __len__

# Without __str__, printing v1 would look like <__main__.Vector object at 0x...>

print("\n--- End of 12_magic_methods.py ---")
