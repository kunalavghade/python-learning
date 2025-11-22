"""
20_testing.py

This file covers:
1. The 'unittest' module (Standard Library).
2. Writing Test Cases.
3. Assertions.
4. Running Tests.
"""

import unittest

# Code to be tested
def add(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# 1. The 'unittest' module
# Create a class that inherits from unittest.TestCase

class TestMathOperations(unittest.TestCase):

    # 2. Writing Test Cases
    # Methods must start with 'test_'
    
    def test_add(self):
        # 3. Assertions
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(-1, -1), -2)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(5, 2), 2.5)

    def test_divide_by_zero(self):
        # Assert that a specific exception is raised
        with self.assertRaises(ValueError):
            divide(10, 0)

# 4. Running Tests
# unittest.main() runs all the test methods.

if __name__ == '__main__':
    print("Running tests...")
    # exit=False allows it to run in some environments (like notebooks or this script)
    # without killing the process.
    unittest.main(exit=False)

print("\n--- End of 20_testing.py ---")
