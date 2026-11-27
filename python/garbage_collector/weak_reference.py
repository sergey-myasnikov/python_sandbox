"""
A weak reference is a pointer to an object in memory that does not increase its reference count (ob_refcnt),
meaning it does not keep the object alive if all normal ("strong") references to it are deleted.

In this example:
1.  Before del:
        Node('A') has a reference count of 1 (only variable a; b.partner is weak and doesn't count).
        Node('B') has a reference count of 2 (variable b + a.partner).
2.  When del a runs: Node('A') drops from 1 to 0 and is immediately destroyed.
    As Node('A') is destroyed, its self._partner attribute (pointing to B) is also destroyed,
    dropping Node('B') from 2 to 1.
3.  When del b runs: Node('B') drops from 1 to 0 and is immediately destroyed.
"""

import gc
import weakref


class Node:
    def __init__(self, name):
        self.name = name
        self._partner = None

    @property
    def partner(self):
        # If _partner is a weakref, call it to get the real object (or None if dead)
        if isinstance(self._partner, weakref.ref):
            return self._partner()
        return self._partner

    @partner.setter
    def partner(self, value):
        self._partner = value

    def __del__(self):
        print(f" -> Memory immediately freed for Node('{self.name}')")


if __name__ == "__main__":
    # 1. Disable the cyclic garbage collector completely
    gc.disable()

    a = Node("A")
    b = Node("B")

    # 2. A holds a STRONG reference to B, while B holds a WEAK reference to A
    a.partner = b
    b.partner = weakref.ref(a)  # Does NOT increase A's reference count!

    print("A's partner:", a.partner.name)  # Output: B
    print("B's partner:", b.partner.name)  # Output: A

    print("\nDeleting 'a' and 'b'...")
    del a
    del b
    print("Done! Notice __del__ ran WITHOUT calling gc.collect().")

    gc.enable()