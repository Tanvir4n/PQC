"""
benchmark_key_signature_size.py
--------------------------------------------------
Measure ECDSA key and signature sizes

Output:
results/csv/ecdsa_size.csv
"""

import os
import sys
import pandas as pd

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.insert(0, PROJECT_ROOT)

from crypto.ecdsa_module import ECDSAModule

OUTPUT_DIR = "results/csv"
os.makedirs(OUTPUT_DIR, exist_ok=True)

OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "ecdsa_size.csv"
)

ecdsa = ECDSAModule()

ecdsa.generate_keys()

message = b"Hybrid Blockchain Transaction"

signature = ecdsa.sign(message)

public_key_size = ecdsa.public_key_size()

private_key_size = ecdsa.private_key_size()

signature_size = ecdsa.signature_size(signature)

df = pd.DataFrame({

    "Method":["ECDSA"],

    "Signature_Size_Bytes":[signature_size],

    "Public_Key_Size_Bytes":[public_key_size],

    "Private_Key_Size_Bytes":[private_key_size]

})

df.to_csv(
    OUTPUT_FILE,
    index=False
)

print("="*50)

print("ECDSA SIZE BENCHMARK")

print("="*50)

print(f"Signature Size : {signature_size} Bytes")

print(f"Public Key Size : {public_key_size} Bytes")

print(f"Private Key Size : {private_key_size} Bytes")

print()

print("CSV Saved :",OUTPUT_FILE)
