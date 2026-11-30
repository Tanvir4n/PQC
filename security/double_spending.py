"""
Double Spending Attack Test
"""

import os
import sys

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.insert(0, PROJECT_ROOT)

from blockchain.blockchain import Blockchain
from blockchain.transaction import Transaction

print("=" * 60)
print("DOUBLE SPENDING ATTACK TEST")
print("=" * 60)

bc = Blockchain()

# Use the SAME transaction object twice
tx = Transaction(
    "Alice",
    "Bob",
    100
)

print("\nAdding First Transaction...")

block, rejected = bc.add_block([tx])

if rejected == 0:
    print("Accepted")
else:
    print("Rejected")

print("\nReplaying SAME Transaction...")

block, rejected = bc.add_block([tx])

if rejected > 0:
    print("Duplicate Transaction Detected")
    print("Double Spending Prevented")
else:
    print("Double Spending Accepted")

print()

print("Blockchain Height :", len(bc.chain))
