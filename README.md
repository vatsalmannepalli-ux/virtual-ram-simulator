# virtual-ram-simulator
 Python simulation of hash table virtual memory allocation with linear probing and search/delete functions and a Python script that pipes PINs in to stress test the lockout mechanism via subprocess.

## Overview
 - memory_model.py : Simulates a 200 slot virtual memory system with a custom hashing, linear probing for collisions, pointer tracking for storage and search/insert/delete functions as well as JSON file saving
 - brute_force.py : Uses Python's subprocess library to pipe inputs into memory_model.py in order to attempt to reset the memory, with JSON file saving.

## How to Run

```bash
python memory_model.py 
python brute_force.py
```
