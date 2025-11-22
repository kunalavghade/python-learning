"""
03_control_flow.py

This file covers how to control the flow of your program:
1. Conditional Statements (if, elif, else).
2. Loops (for, while).
3. Loop Control Statements (break, continue).
"""

# 1. Conditional Statements
# Execute code only if a certain condition is met.

score = 85

print(f"Score: {score}")
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")


# 2. Loops
# Repeat a block of code multiple times.

# For Loop
# Useful when you know how many times you want to loop.
print("\nFor Loop (counting 0 to 4):")
for i in range(5): # range(5) generates numbers 0, 1, 2, 3, 4
    print(f"Iteration {i}")

# While Loop
# Useful when you want to loop as long as a condition is True.
print("\nWhile Loop (countdown):")
count = 3
while count > 0:
    print(count)
    count -= 1
print("Liftoff!")


# 3. Loop Control Statements

# Break: Exits the loop immediately.
print("\nBreak Example:")
for i in range(10):
    if i == 5:
        print("Breaking at 5")
        break
    print(i, end=" ") # end=" " prints on the same line
print()

# Continue: Skips the rest of the current iteration and goes to the next one.
print("\nContinue Example (printing odd numbers):")
for i in range(10):
    if i % 2 == 0: # If even
        continue   # Skip print
    print(i, end=" ")
print()

print("\n--- End of 03_control_flow.py ---")
