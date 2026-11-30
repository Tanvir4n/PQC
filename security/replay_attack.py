"""
Replay Attack Test
------------------
Tests whether replaying the same signed transaction
is accepted or rejected.
"""

import os
import sys

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.insert(0, PROJECT_ROOT)

from crypto.hybrid_module import HybridModule
from blockchain.transaction import Transaction

print("=" * 60)
print("REPLAY ATTACK TEST")
print("=" * 60)

# Initialize Hybrid Signature Module
hybrid = HybridModule()

# Create a transaction
tx = Transaction(
    "Alice",
    "Bob",
    100
)

message = tx.serialize()

# Sign the transaction
signature = hybrid.sign(message)

# First verification (Original Transaction)
first = hybrid.verify(
    message,
    signature
)

print("Original Transaction Verification :", first)

# Replay the exact same transaction
second = hybrid.verify(
    message,
    signature
)

print("Replay Transaction Verification   :", second)

print()

if second:
    print("Replay attack was accepted.")
    print("Current implementation does NOT prevent replay attacks.")
else:
    print("Replay attack prevented.")
