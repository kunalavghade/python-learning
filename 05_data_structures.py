"""
05_data_structures.py

This file covers the four built-in data structures in Python:
1. Lists (Ordered, mutable, allows duplicates).
2. Tuples (Ordered, immutable, allows duplicates).
3. Sets (Unordered, mutable, NO duplicates).
4. Dictionaries (Ordered*, mutable, key-value pairs).
   *Ordered since Python 3.7
5. List Comprehensions (Concise way to create lists).
"""

# 1. Lists
# Created with square brackets []

fruits = ["apple", "banana", "cherry"]
print(f"List: {fruits}")

fruits.append("date")      # Add to end
fruits.insert(1, "blueberry") # Insert at index
print(f"Modified List: {fruits}")

print(f"First item: {fruits[0]}")
print(f"Last item: {fruits[-1]}") # Negative indexing

# Slicing [start:end:step]
print(f"Slice [1:3]: {fruits[1:3]}")


# 2. Tuples
# Created with parentheses ()
# Cannot be changed after creation (Immutable)

coordinates = (10, 20)
print(f"\nTuple: {coordinates}")
# coordinates[0] = 15 # This would raise an error


# 3. Sets
# Created with curly braces {} or set()
# Useful for removing duplicates and set operations

unique_numbers = {1, 2, 2, 3, 3, 3}
print(f"\nSet (duplicates removed): {unique_numbers}")

set_a = {1, 2, 3}
set_b = {3, 4, 5}
print(f"Union: {set_a | set_b}")
print(f"Intersection: {set_a & set_b}")


# 4. Dictionaries
# Created with curly braces {} with key:value pairs

person = {
    "name": "Alice",
    "age": 30,
    "city": "Paris"
}
print(f"\nDictionary: {person}")

print(f"Name: {person['name']}")
person["email"] = "alice@example.com" # Add new key-value
print(f"Updated Dictionary: {person}")

# Iterating over dictionary
print("Keys and Values:")
for key, value in person.items():
    print(f"  {key}: {value}")


# 5. List Comprehensions
# [expression for item in iterable if condition]

numbers = [1, 2, 3, 4, 5]
squares = [x**2 for x in numbers]
print(f"\nSquares (List Comp): {squares}")

even_squares = [x**2 for x in numbers if x % 2 == 0]
print(f"Even Squares: {even_squares}")

print("\n--- End of 05_data_structures.py ---")
