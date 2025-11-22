"""
02_data_types_and_operators.py

This file covers:
1. Standard Data Types (int, float, str, bool).
2. Arithmetic Operators (+, -, *, /, //, %, **).
3. Comparison Operators (==, !=, >, <, >=, <=).
4. Logical Operators (and, or, not).
"""

# 1. Standard Data Types
# Python has several built-in data types.

# Integer (int): Whole numbers
x = 10
y = -5
print(f"Integer x: {x}, type: {type(x)}")

# Float (float): Decimal numbers
pi = 3.14159
print(f"Float pi: {pi}, type: {type(pi)}")

# String (str): Text
greeting = "Hello"
print(f"String greeting: {greeting}, type: {type(greeting)}")

# Boolean (bool): True or False
is_python_fun = True
print(f"Boolean is_python_fun: {is_python_fun}, type: {type(is_python_fun)}")


# 2. Arithmetic Operators
a = 10
b = 3

print(f"\nArithmetic with a={a}, b={b}:")
print(f"Addition (a + b): {a + b}")
print(f"Subtraction (a - b): {a - b}")
print(f"Multiplication (a * b): {a * b}")
print(f"Division (a / b): {a / b}")         # Returns a float
print(f"Floor Division (a // b): {a // b}") # Returns an int (discards decimal)
print(f"Modulus (a % b): {a % b}")          # Returns the remainder
print(f"Exponentiation (a ** b): {a ** b}") # a to the power of b


# 3. Comparison Operators
# These return a Boolean value (True or False)

print(f"\nComparisons with a={a}, b={b}:")
print(f"Equal (a == b): {a == b}")
print(f"Not Equal (a != b): {a != b}")
print(f"Greater Than (a > b): {a > b}")
print(f"Less Than (a < b): {a < b}")


# 4. Logical Operators
# Used to combine conditional statements

t = True
f = False

print(f"\nLogical Operators with t={t}, f={f}:")
print(f"and (t and f): {t and f}") # True if BOTH are True
print(f"or (t or f): {t or f}")   # True if AT LEAST ONE is True
print(f"not (not t): {not t}")    # Inverses the value

print("\n--- End of 02_data_types_and_operators.py ---")
