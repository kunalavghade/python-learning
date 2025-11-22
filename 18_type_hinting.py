"""
18_type_hinting.py

This file covers:
1. Basic Type Hints (int, str, bool).
2. The 'typing' module (List, Dict, Tuple, Optional, Union).
3. Static Type Checking (concept).
"""

# 1. Basic Type Hints
# Python is dynamically typed, but hints help with readability and tooling.

def greeting(name: str) -> str:
    return "Hello " + name

age: int = 25
height: float = 5.9
is_active: bool = True

print(greeting("Alice"))


# 2. The 'typing' module
# For more complex types (Lists, Dictionaries, etc.)
# Note: In Python 3.9+, you can often use built-in types (list, dict) directly.

from typing import List, Dict, Tuple, Optional, Union

# List of integers
numbers: List[int] = [1, 2, 3]

# Dictionary with string keys and integer values
scores: Dict[str, int] = {"Alice": 90, "Bob": 85}

# Tuple with specific types
point: Tuple[int, int] = (10, 20)

# Optional: Can be the type OR None
def find_user(user_id: int) -> Optional[str]:
    if user_id == 1:
        return "Alice"
    return None

# Union: Can be one of multiple types
def process_id(id: Union[int, str]) -> None:
    print(f"Processing ID: {id}")

process_id(101)
process_id("A-101")


# 3. Static Type Checking
# Type hints are ignored by Python at runtime.
# To enforce them, you use a static type checker like 'mypy'.
# Command: mypy 18_type_hinting.py

print("\n--- End of 18_type_hinting.py ---")
