"""
06_modules_and_packages.py

This file covers:
1. Importing built-in modules.
2. Importing specific functions from modules.
3. Creating and importing your own modules.
"""

# 1. Importing Built-in Modules
# Python comes with a "Batteries Included" standard library.

import math
import random
import datetime

print(f"Pi: {math.pi}")
print(f"Square root of 16: {math.sqrt(16)}")

random_num = random.randint(1, 10)
print(f"Random number (1-10): {random_num}")

today = datetime.date.today()
print(f"Today's date: {today}")


# 2. Importing Specific Items
# You can import just what you need to save memory or typing.

from math import factorial as fact

print(f"Factorial of 5: {fact(5)}")


# 3. Creating and Importing Your Own Modules
# Any .py file is a module.
# We can import functions from the files we created earlier!

# Let's import the 'add' function from '04_functions.py'
# Note: Since the filename starts with a number, standard import syntax
# like 'import 04_functions' won't work directly in Python syntax.
# Usually, module names should not start with numbers.
# However, we can use importlib for this demonstration or just explain the concept.

import importlib

# Using importlib to import a module with a name starting with a number
try:
    funcs_module = importlib.import_module("04_functions")
    print(f"\nImported 04_functions successfully.")
    # Using a function from that module
    print(f"Using imported add function: 10 + 20 = {funcs_module.add(10, 20)}")
except ImportError:
    print("\nCould not import 04_functions. Make sure it exists in the same directory.")

# In a real project, you would name your file 'my_utils.py' and do:
# import my_utils
# my_utils.some_function()

print("\n--- End of 06_modules_and_packages.py ---")
