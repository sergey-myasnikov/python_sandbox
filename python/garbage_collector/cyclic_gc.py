"""
Python manages memory automatically using a combination of
    reference counting (primary mechanism)
    and a generational cyclic garbage collector (secondary mechanism).

While reference counting handles the vast majority of memory cleanup instantly,
the cyclic garbage collector catches isolated reference loops that reference counting misses.


The Problem: Reference Cycles
Reference counting fails when objects reference each other in a closed loop—known as a reference cycle.

In the below example, Node A references Node B, and Node B references Node A.
Even after del a, b removes the external variables, a and b still point to each other.
Their reference counts remain at 1 instead of dropping to 0,
which would cause a memory leak if Python relied solely on reference counting.


Controlling the Collector

Developers rarely need to touch the garbage collector,
but the gc module provides manual controls when optimizing performance:
    gc.collect()
        Forces an immediate garbage collection sweep.
    gc.disable() / gc.enable()
        Turns the automatic cyclic collector off or on (reference counting always remains active).

"""

import gc
import ctypes

class Node:
    def __init__(self, name):
        self.name = name
        self.partner = None

    def __del__(self):
        # Python calls this method the exact moment the object's memory is freed
        print(f" -> Memory freed for Node('{self.name}')")

# 1. Turn off automatic cyclic GC so we can trigger it manually
gc.disable()

print("--- Step 1: Create two objects ---")
a = Node("A")
b = Node("B")

# Save their raw memory addresses so we can peek at ob_refcnt after `del`
addr_a = id(a)
addr_b = id(b)

print("\n--- Step 2: Link them in a cycle ---")
a.partner = b
b.partner = a

print("\n--- Step 3: Delete external variables ---")
del a
del b
print("Variables 'a' and 'b' deleted, but __del__ has NOT run yet!")

# Peek directly at raw ob_refcnt in memory (both are still 1!)
refcount_a = ctypes.c_long.from_address(addr_a).value
refcount_b = ctypes.c_long.from_address(addr_b).value
print(f"Hidden refcount in memory -> Node A: {refcount_a}, Node B: {refcount_b}")

print("\n--- Step 4: Run cyclic garbage collector ---")
unreachable_objects = gc.collect()
print(f"gc.collect() found and cleaned up {unreachable_objects} unreachable objects.")

alive_ids = {id(obj) for obj in gc.get_objects()}
print("Is addr_a still alive?", addr_a in alive_ids)  # False after gc.collect()
print("Is addr_b still alive?", addr_b in alive_ids)  # False after gc.collect()

# Re-enable automatic GC
gc.enable()