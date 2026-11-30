"""
Benchmark Dilithium Key & Signature Sizes
"""

import os
import sys
import pandas as pd

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.insert(0, PROJECT_ROOT)

from crypto.dilithium_module import DilithiumModule

OUTPUT_DIR = "results/csv"
os.makedirs(OUTPUT_DIR, exist_ok=True)

OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "dilithium_size.csv"
)

d = DilithiumModule()

d.generate_keys()

message = b"Hybrid Blockchain Transaction"

signature = d.sign(message)

df = pd.DataFrame({

    "Method": ["ML-DSA-65"],

    "Signature_Size_Bytes": [
        d.signature_size(signature)
    ],

    "Public_Key_Size_Bytes": [
        d.public_key_size()
    ],

    "Private_Key_Size_Bytes": [
        d.private_key_size()
    ]

})

df.to_csv(
    OUTPUT_FILE,
    index=False
)

print("=" * 50)
print("DILITHIUM SIZE BENCHMARK")
print("=" * 50)

print(f"Signature Size : {d.signature_size(signature)} Bytes")
print(f"Public Key Size : {d.public_key_size()} Bytes")
print(f"Private Key Size : {d.private_key_size()} Bytes")

print()

print("CSV Saved ->", OUTPUT_FILE)
