"""
Proposed Hybrid Key Generation
Minimum & Maximum Finder
"""

import pandas as pd

# Read benchmark CSV
df = pd.read_csv("results/csv/hybrid_keygen.csv")

minimum = df["KeyGen_ms"].min()
maximum = df["KeyGen_ms"].max()

print("=" * 60)
print("PROPOSED HYBRID KEY GENERATION")
print("=" * 60)

print(f"Minimum : {minimum:.6f} ms")
print(f"Maximum : {maximum:.6f} ms")
