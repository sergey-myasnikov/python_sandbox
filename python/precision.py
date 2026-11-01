"""
Computers calculate in binary, not in decimal.
"""
from decimal import *

if __name__ == '__main__':

    print(0.3 - 0.2 == 0.1)  # False
    print(0.3 - 0.2)  # 0.09999999999999998

    # Operation order matters
    print(0.1 + 0.2 + 0.3 == 0.3 + 0.2 + 0.1)  # False
    print(f"{0.3 + 0.2 + 0.1}, {0.1 + 0.2 + 0.3}")  # 0.6, 0.6000000000000001

    # Fix it by setting precision
    getcontext().prec = 6
    print(Decimal("0.3") - Decimal("0.2"))  # 0.1
    print(Decimal("0.3") - Decimal("0.2") == Decimal("0.1"))  # True

    a = Decimal("0.1") + Decimal("0.2") + Decimal("0.3")
    b = Decimal("0.3") + Decimal("0.2") + Decimal("0.1")
    print(a == b) # True
    print(f"{a}, {b}")  # 0.6, 0.6
