"""
Benchmark Dilithium (ML-DSA-65) Key Generation
"""

import os
import sys
import time
import statistics
import pandas as pd
from scipy.stats import t

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.insert(0, PROJECT_ROOT)

from crypto.dilithium_module import DilithiumModule

NUM_RUNS = 1000
WARMUP = 20

OUTPUT_DIR = "results/csv"
os.makedirs(OUTPUT_DIR, exist_ok=True)

OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "dilithium_keygen.csv"
)

# -----------------------------
# Warmup
# -----------------------------

for _ in range(WARMUP):
    d = DilithiumModule()
    d.generate_keys()

# -----------------------------
# Benchmark
# -----------------------------

times = []

print("=" * 60)
print("DILITHIUM KEY GENERATION BENCHMARK")
print("=" * 60)

for i in range(NUM_RUNS):

    d = DilithiumModule()

    start = time.perf_counter_ns()

    d.generate_keys()

    end = time.perf_counter_ns()

    elapsed = (end - start) / 1_000_000

    times.append(elapsed)

    if (i + 1) % 100 == 0:
        print(f"Completed {i+1}/{NUM_RUNS}")

# -----------------------------
# Statistics
# -----------------------------

mean = statistics.mean(times)
median = statistics.median(times)
std = statistics.stdev(times)
minimum = min(times)
maximum = max(times)

margin = (
    t.ppf(0.975, len(times)-1)
    * (std / (len(times)**0.5))
)

ci_low = mean - margin
ci_high = mean + margin

# -----------------------------
# Save CSV
# -----------------------------

df = pd.DataFrame({

    "Run": range(1, NUM_RUNS + 1),

    "KeyGen_ms": times

})

df.to_csv(OUTPUT_FILE, index=False)

# -----------------------------
# Print
# -----------------------------

print("\n" + "=" * 60)
print("RESULT")
print("=" * 60)

print(f"Runs          : {NUM_RUNS}")
print(f"Mean          : {mean:.6f} ms")
print(f"Median        : {median:.6f} ms")
print(f"Std Dev       : {std:.6f}")
print(f"Minimum       : {minimum:.6f} ms")
print(f"Maximum       : {maximum:.6f} ms")
print(f"95% CI        : [{ci_low:.6f}, {ci_high:.6f}]")

print()

print("CSV Saved ->", OUTPUT_FILE)
