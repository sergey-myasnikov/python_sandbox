"""
Python manages memory automatically using a combination of
    reference counting (primary mechanism)
    and a generational cyclic garbage collector (secondary mechanism).


Reference Counting (Primary Mechanism)

Reference counting handles the vast majority of memory cleanup.

In CPython, every object in memory contains a counter (ob_refcnt)
that tracks how many variables, containers, or other objects currently point to it.

    Incrementing.
    The count goes up when an object is assigned to a variable, added to a list/dictionary,
    or passed as an argument to a function.

    Decrementing.
    The count goes down when a variable goes out of scope, is reassigned to something else,
    or is explicitly deleted using del.

    Immediate Deallocation.
    The exact moment an object’s reference count drops to 0, Python immediately frees its memory.
    You can inspect any object's reference count using sys.getrefcount(obj)

"""

import sys
import ctypes


class Node:

    def __init__(self, name):
        self.name = name

    def __del__(self):
        print(f" -> Memory immediately freed for Node('{self.name}')")


def reference_count_example():
    """
    The count is always 1 higher than expected
    because passing my_list as an argument into the getrefcount() function
    temporarily creates an extra reference while the function runs.

    """
    # Create a list (reference count starts at 1)
    my_list = [1, 2, 3]
    print("Initial count:", sys.getrefcount(my_list))  # Output: 2

    # Add another reference to the same object
    another_ref = my_list
    print("After new variable:", sys.getrefcount(my_list))  # Output: 3

    # Put it inside another container
    wrapper = [my_list]
    print("Inside a list:", sys.getrefcount(my_list))  # Output: 4

    # Remove references
    del another_ref
    wrapper.clear()
    print("After cleanup:", sys.getrefcount(my_list))  # Output: 2

def get_exact_refcount(obj, extra=False):
    """
    In CPython, ob_refcnt is the very first field in the C struct at memory address id(obj)
    """
    if extra:
        extra1 = obj  # Increments obj refcount by 1
    return ctypes.c_long.from_address(id(obj)).value

def reference_count_gc_example():
    obj = Node("A")

    print("Initial count:", sys.getrefcount(obj))  # 2
    obj2 = obj
    print("After new variable:", sys.getrefcount(obj))  # 3
    obj = None
    obj2 = None  # Node.__del__ is called


if __name__ == "__main__":

    reference_count_example()

    data = {"a": 1}
    # Output: 3 (from data, from get_exact_refcount(data) and from id(obj)
    print("Exact count:", get_exact_refcount(data))
    extra2 = data  # Plus 1 refcount
    # Output: 5 (3 + extra1 + extra2)
    print("Exact count:", get_exact_refcount(data, True))

    reference_count_gc_example()