"""
08_exception_handling.py

This file covers:
1. Try, Except, Else, Finally blocks.
2. Handling specific exceptions.
3. Raising exceptions.
"""

# 1. Basic Try-Except
# Prevents the program from crashing when an error occurs.

print("Example 1: Division by zero")
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: You cannot divide by zero!")


# 2. Handling Multiple Exceptions & Else/Finally

print("\nExample 2: Input validation")
def process_input(value):
    try:
        number = int(value)
        result = 100 / number
    except ValueError:
        print("Error: Please enter a valid number.")
    except ZeroDivisionError:
        print("Error: Number cannot be zero.")
    else:
        # Executed if NO exception occurs
        print(f"Success! Result is {result}")
    finally:
        # Always executed, regardless of error
        print("Execution complete.")

process_input("10")  # Valid
process_input("0")   # ZeroDivisionError
process_input("abc") # ValueError


# 3. Raising Exceptions
# You can trigger errors manually when something is wrong.

print("\nExample 3: Raising exceptions")
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    print(f"Age is {age}")

try:
    check_age(-5)
except ValueError as e:
    print(f"Caught an error: {e}")

print("\n--- End of 08_exception_handling.py ---")
