"""
07_file_handling.py

This file covers:
1. Reading from files.
2. Writing to files.
3. Using 'with' statement (Context Managers) for safe file handling.
"""

filename = "example_file.txt"

# 1. Writing to a file
# Mode 'w' opens for writing (overwrites existing).
# Mode 'a' opens for appending.

print(f"Writing to {filename}...")
with open(filename, "w") as file:
    file.write("Hello, this is line 1.\n")
    file.write("This is line 2.\n")
    file.write("Python file handling is easy.\n")

# The 'with' statement automatically closes the file, even if errors occur.


# 2. Reading from a file
# Mode 'r' opens for reading (default).

print(f"\nReading from {filename}:")
try:
    with open(filename, "r") as file:
        content = file.read() # Reads the entire file
        print("--- File Content ---")
        print(content)
        print("--------------------")
except FileNotFoundError:
    print(f"Error: {filename} not found.")


# 3. Reading line by line
# Useful for large files to avoid loading everything into memory.

print(f"\nReading {filename} line by line:")
with open(filename, "r") as file:
    for line in file:
        print(f"Line: {line.strip()}") # strip() removes the newline character


# Clean up (optional, deleting the file we created)
import os
# os.remove(filename)
# print(f"\n{filename} deleted.")
print(f"\n(File {filename} was kept for you to inspect)")

print("\n--- End of 07_file_handling.py ---")
