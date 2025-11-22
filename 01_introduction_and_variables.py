"""
01_introduction_and_variables.py

This file introduces the very basics of Python:
1. Printing output to the console.
2. Comments (how to write text that Python ignores).
3. Variables (storing data).
4. Basic Input (getting data from the user).

How to run:
python 01_introduction_and_variables.py
"""

# 1. Hello World
# The print() function is used to output text to the console.
print("Hello, World!")
print("Welcome to your Python learning journey.")

# 2. Comments
# Lines starting with '#' are comments. Python ignores them.
# They are useful for explaining your code.

"""
This is a multi-line comment (or docstring).
It is often used at the top of files or functions
to describe what they do.
"""

# 3. Variables
# Variables are containers for storing data values.
# You don't need to declare the type of a variable in Python; it is inferred.

name = "Alice"       # A string (text)
age = 30             # An integer (whole number)
height = 5.8         # A float (decimal number)
is_student = True    # A boolean (True or False)

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Height: {height}")
print(f"Is Student: {is_student}")

# You can change the value of a variable
age = 31
print(f"Updated Age: {age}")

# 4. Basic Input
# The input() function pauses the program and waits for the user to type something.
# It always returns a string.

# Uncomment the lines below to test input (commented out for automated testing flow)
# user_name = input("What is your name? ")
# print(f"Nice to meet you, {user_name}!")

print("\n--- End of 01_introduction_and_variables.py ---")
