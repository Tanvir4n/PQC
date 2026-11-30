"""
Forgery Attack Test
-------------------
Tamper with the signature and verify that
the Hybrid Digital Signature rejects it.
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
print("FORGERY ATTACK TEST")
print("=" * 60)

# Initialize Hybrid Module
hybrid = HybridModule()

# Create Transaction
tx = Transaction(
    "Alice",
    "Bob",
    250
)

message = tx.serialize()

# Original Signature
signature = hybrid.sign(message)

print("Original Verification :",
      hybrid.verify(message, signature))

# --------------------------------------
# Copy the signature
# --------------------------------------

fake_signature = dict(signature)

# Tamper with the ECDSA signature
ecdsa = bytearray(fake_signature["ecdsa_signature"])

ecdsa[0] ^= 0xFF

fake_signature["ecdsa_signature"] = bytes(ecdsa)

print()

print("Forged Verification :",
      hybrid.verify(message, fake_signature))

print()

if hybrid.verify(message, fake_signature):

    print("Forgery attack succeeded.")

else:

    print("Forgery attack prevented successfully.")
