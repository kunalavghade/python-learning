"""
15_context_managers.py

This file covers:
1. What is a Context Manager? (The 'with' statement).
2. Creating custom Context Managers (Class-based).
3. Creating custom Context Managers (Generator-based with contextlib).
"""

# 1. What is a Context Manager?
# It manages resources (like files, network connections) to ensure they are
# properly acquired and released.

# Example (File handling):
# with open('file.txt', 'w') as f:
#     f.write('hello')
# File is automatically closed here.


# 2. Custom Context Manager (Class-based)
# Must implement __enter__ and __exit__.

class ManagedFile:
    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        print(f"Opening file: {self.filename}")
        self.file = open(self.filename, 'w')
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()
        print(f"Closing file: {self.filename}")
        # Return True to suppress exceptions, False to propagate them
        if exc_type:
            print(f"Exception occurred: {exc_val}")
        return True # Suppress exception for demo

print("Class-based Context Manager:")
with ManagedFile('test_ctx.txt') as f:
    f.write('Testing custom context manager')
    # raise ValueError("Oops") # Uncomment to test exception handling


# 3. Custom Context Manager (Generator-based)
# Using contextlib.contextmanager decorator.

from contextlib import contextmanager

@contextmanager
def open_managed_file(filename):
    print(f"Opening file (generator): {filename}")
    f = open(filename, 'w')
    try:
        yield f
    finally:
        f.close()
        print(f"Closing file (generator): {filename}")

print("\nGenerator-based Context Manager:")
with open_managed_file('test_ctx_gen.txt') as f:
    f.write('Testing generator context manager')

# Cleanup
import os
try:
    os.remove('test_ctx.txt')
    os.remove('test_ctx_gen.txt')
except:
    pass

print("\n--- End of 15_context_managers.py ---")
