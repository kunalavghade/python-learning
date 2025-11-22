"""
13_iterators_and_generators.py

This file covers:
1. Iterables vs Iterators.
2. Creating custom Iterators (__iter__ and __next__).
3. Generators (yield keyword).
4. Generator Expressions.
"""

# 1. Iterables vs Iterators
# An iterable is an object you can loop over (e.g., list, string).
# An iterator is an object that remembers its state and produces the next value.

my_list = [1, 2, 3]
my_iter = iter(my_list) # Get an iterator from an iterable

print(next(my_iter)) # 1
print(next(my_iter)) # 2
print(next(my_iter)) # 3
# print(next(my_iter)) # StopIteration Error


# 2. Creating Custom Iterators

class CountDown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        num = self.current
        self.current -= 1
        return num

print("\nCustom Iterator:")
for num in CountDown(3):
    print(num)


# 3. Generators
# A simpler way to create iterators using functions and 'yield'.
# When called, it returns a generator object but doesn't start execution immediately.

def count_up(end):
    current = 1
    while current <= end:
        yield current # Pauses execution and returns value
        current += 1

print("\nGenerator Function:")
gen = count_up(3)
for num in gen:
    print(num)


# 4. Generator Expressions
# Similar to list comprehensions, but returns a generator (lazy evaluation).
# Saves memory for large datasets.

squares_gen = (x**2 for x in range(1000000)) # Uses () instead of []

print(f"\nGenerator Expression: {squares_gen}")
print(f"First value: {next(squares_gen)}")
print(f"Second value: {next(squares_gen)}")

import sys
# Compare memory usage
list_comp = [x**2 for x in range(1000)]
gen_exp = (x**2 for x in range(1000))

print(f"\nSize of List: {sys.getsizeof(list_comp)} bytes")
print(f"Size of Generator: {sys.getsizeof(gen_exp)} bytes")

print("\n--- End of 13_iterators_and_generators.py ---")
