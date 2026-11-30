"""
benchmark_sign.py
-----------------------------------------
Benchmark ECDSA Signing Time

Output:
results/csv/ecdsa_sign.csv
"""

import os
import sys
import time
import statistics

import pandas as pd
from scipy.stats import t

# ---------------------------------------------------
# Fix import path
# ---------------------------------------------------
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, PROJECT_ROOT)

from crypto.ecdsa_module import ECDSAModule

# ---------------------------------------------------
# Config
# ---------------------------------------------------

NUM_RUNS = 1000

OUTPUT_DIR = "results/csv"

OUTPUT_FILE = os.path.join(OUTPUT_DIR, "ecdsa_sign.csv")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------------------------------------------
# Generate Keys Once
# ---------------------------------------------------

ecdsa = ECDSAModule()

ecdsa.generate_keys()

message = b"Hybrid Blockchain Transaction"

# ---------------------------------------------------
# Benchmark
# ---------------------------------------------------

times = []

print("=" * 60)
print("ECDSA SIGNING BENCHMARK")
print("=" * 60)

for i in range(NUM_RUNS):

    start = time.perf_counter()

    signature = ecdsa.sign(message)

    end = time.perf_counter()

    elapsed = (end - start) * 1000

    times.append(elapsed)

    if (i + 1) % 100 == 0:
        print(f"Completed {i+1}/{NUM_RUNS}")

# ---------------------------------------------------
# Statistics
# ---------------------------------------------------

mean_time = statistics.mean(times)

median_time = statistics.median(times)

std_time = statistics.stdev(times)

minimum = min(times)

maximum = max(times)

confidence = 0.95

margin = (
    t.ppf((1 + confidence) / 2., len(times)-1)
    * (std_time / (len(times)**0.5))
)

ci_low = mean_time - margin

ci_high = mean_time + margin

# ---------------------------------------------------
# Save CSV
# ---------------------------------------------------

df = pd.DataFrame({

    "Run": range(1, NUM_RUNS + 1),

    "Sign_ms": times

})

df.to_csv(OUTPUT_FILE, index=False)

# ---------------------------------------------------
# Print
# ---------------------------------------------------

print("\n")

print("=" * 60)
print("RESULT")
print("=" * 60)

print(f"Runs          : {NUM_RUNS}")

print(f"Mean          : {mean_time:.6f} ms")

print(f"Median        : {median_time:.6f} ms")

print(f"Std Dev       : {std_time:.6f}")

print(f"Minimum       : {minimum:.6f} ms")

print(f"Maximum       : {maximum:.6f} ms")

print(f"95% CI        : [{ci_low:.6f}, {ci_high:.6f}]")

print()

print("CSV Saved ->", OUTPUT_FILE)
