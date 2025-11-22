"""
14_decorators_and_closures.py

This file covers:
1. Closures (Functions returning functions).
2. Decorators (Modifying function behavior).
3. Decorator Syntax (@symbol).
4. Decorators with Arguments.
"""

# 1. Closures
# A function that remembers values in the enclosing scope even if they are not present in memory.

def outer_func(msg):
    def inner_func():
        print(f"Message: {msg}")
    return inner_func

my_func = outer_func("Hello")
my_func() # Still has access to 'msg'


# 2. Decorators
# A function that takes another function and extends its behavior without modifying it.

def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

def say_hello():
    print("Hello!")

decorated_hello = my_decorator(say_hello)
print("\nManual Decorator:")
decorated_hello()


# 3. Decorator Syntax
# Using @ to apply a decorator.

@my_decorator
def say_bye():
    print("Bye!")

print("\nUsing @ Syntax:")
say_bye()


# 4. Real-world Example: Timing a function

import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Function {func.__name__} took {end - start:.5f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(0.5)
    print("Finished slow function")

print("\nTiming Example:")
slow_function()

print("\n--- End of 14_decorators_and_closures.py ---")
