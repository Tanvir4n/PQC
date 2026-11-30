"""
MITM (Man-in-the-Middle) Attack Test
------------------------------------
Modifies transaction data while keeping
the original hybrid signature.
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
print("MAN-IN-THE-MIDDLE ATTACK TEST")
print("=" * 60)

# Initialize Hybrid Module
hybrid = HybridModule()

# Original Transaction
original_tx = Transaction(
    "Alice",
    "Bob",
    100
)

original_message = original_tx.serialize()

# Sign Original Transaction
signature = hybrid.sign(original_message)

print("Original Verification :",
      hybrid.verify(original_message, signature))

print()

# -----------------------------
# Attacker Modifies Transaction
# -----------------------------

tampered_tx = Transaction(
    "Alice",
    "Bob",
    1000000
)

tampered_message = tampered_tx.serialize()

print("Tampered Verification :",
      hybrid.verify(tampered_message, signature))

print()

if hybrid.verify(tampered_message, signature):

    print("MITM attack succeeded.")

else:

    print("MITM attack prevented successfully.")
