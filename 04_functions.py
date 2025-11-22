"""
04_functions.py

This file covers:
1. Defining and Calling Functions.
2. Arguments and Return Values.
3. Default Arguments and Keyword Arguments.
4. Variable-length Arguments (*args, **kwargs).
5. Lambda Functions (Anonymous functions).
6. Scope (Local vs Global).
"""

# 1. Defining and Calling Functions
# Use the 'def' keyword.

def greet():
    """Prints a simple greeting."""
    print("Hello from a function!")

greet() # Calling the function


# 2. Arguments and Return Values

def add(a, b):
    """Returns the sum of a and b."""
    return a + b

result = add(5, 3)
print(f"5 + 3 = {result}")


# 3. Default Arguments and Keyword Arguments

def introduce(name, role="Student"):
    """Introduces a person with a default role."""
    print(f"I am {name}, and I am a {role}.")

introduce("Alice")             # Uses default role
introduce("Bob", role="Teacher") # Overrides default role
introduce(role="Engineer", name="Charlie") # Keyword arguments (order doesn't matter)


# 4. Variable-length Arguments (*args, **kwargs)

def sum_all(*args):
    """Sum any number of positional arguments."""
    # args is a tuple of arguments
    total = 0
    for num in args:
        total += num
    return total

print(f"Sum of 1, 2, 3, 4: {sum_all(1, 2, 3, 4)}")

def print_info(**kwargs):
    """Print any number of keyword arguments."""
    # kwargs is a dictionary
    print("Info:")
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

print_info(name="Dave", age=40, city="New York")


# 5. Lambda Functions
# Small anonymous functions defined with the 'lambda' keyword.
# Syntax: lambda arguments : expression

square = lambda x: x * x
print(f"Square of 5: {square(5)}")

# Often used with functions like map(), filter(), sorted()
numbers = [1, 2, 3, 4, 5]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {evens}")


# 6. Scope
# Variables defined inside a function are local.
# Variables defined outside are global.

global_var = "I am global"

def scope_test():
    local_var = "I am local"
    print(f"Inside: {global_var}")
    print(f"Inside: {local_var}")

scope_test()
print(f"Outside: {global_var}")
# print(local_var) # This would raise an error because local_var is not defined here.

print("\n--- End of 04_functions.py ---")
