"""
17_asyncio.py

This file covers:
1. Asynchronous Programming concepts.
2. async and await keywords.
3. Creating and running an Event Loop.
"""

import asyncio
import time

# 1. Synchronous (Blocking) Code
def sync_task(name, delay):
    print(f"Sync Task {name} starting...")
    time.sleep(delay)
    print(f"Sync Task {name} finished.")

# 2. Asynchronous (Non-blocking) Code
# Coroutine function defined with 'async def'

async def async_task(name, delay):
    print(f"Async Task {name} starting...")
    # await pauses this function, allowing other tasks to run
    await asyncio.sleep(delay) 
    print(f"Async Task {name} finished.")

async def main():
    print("--- Synchronous Execution ---")
    start = time.time()
    sync_task("A", 1)
    sync_task("B", 1)
    print(f"Sync Total Time: {time.time() - start:.2f}s")

    print("\n--- Asynchronous Execution ---")
    start = time.time()
    # Schedule both tasks to run concurrently
    task1 = asyncio.create_task(async_task("C", 1))
    task2 = asyncio.create_task(async_task("D", 1))
    
    # Wait for both to complete
    await task1
    await task2
    print(f"Async Total Time: {time.time() - start:.2f}s")

# 3. Running the Event Loop
if __name__ == "__main__":
    # asyncio.run() creates the event loop and runs the main coroutine
    asyncio.run(main())

print("\n--- End of 17_asyncio.py ---")
