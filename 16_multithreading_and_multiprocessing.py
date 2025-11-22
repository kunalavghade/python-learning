"""
16_multithreading_and_multiprocessing.py

This file covers:
1. Threading (I/O bound tasks).
2. Multiprocessing (CPU bound tasks).
3. The Global Interpreter Lock (GIL).
"""

import time
import threading
import multiprocessing

# 1. Threading
# Good for I/O bound tasks (waiting for network, disk, user input).
# Threads share the same memory space.

def print_numbers():
    for i in range(5):
        time.sleep(0.1)
        print(f"Thread 1: {i}")

def print_letters():
    for letter in 'abcde':
        time.sleep(0.1)
        print(f"Thread 2: {letter}")

print("Starting Threads...")
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)

t1.start()
t2.start()

t1.join() # Wait for t1 to finish
t2.join() # Wait for t2 to finish
print("Threads finished.")


# 2. Multiprocessing
# Good for CPU bound tasks (heavy calculations).
# Processes have separate memory spaces and bypass the GIL.

def square_numbers():
    for i in range(5):
        time.sleep(0.1)
        print(f"Process 1: {i*i}")

def cube_numbers():
    for i in range(5):
        time.sleep(0.1)
        print(f"Process 2: {i*i*i}")

# Note: In some environments (like Windows), multiprocessing code needs to be
# inside 'if __name__ == "__main__":' block.

if __name__ == "__main__":
    print("\nStarting Processes...")
    p1 = multiprocessing.Process(target=square_numbers)
    p2 = multiprocessing.Process(target=cube_numbers)

    p1.start()
    p2.start()

    p1.join()
    p2.join()
    print("Processes finished.")


# 3. The GIL (Global Interpreter Lock)
# A mutex that allows only one thread to hold the control of the Python interpreter.
# This means even in a multi-threaded program, only one thread executes Python bytecode at a time.
# This is why Threading is not ideal for CPU-heavy tasks in Python, but Multiprocessing is.

print("\n--- End of 16_multithreading_and_multiprocessing.py ---")
