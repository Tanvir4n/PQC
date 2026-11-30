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

from crypto.hybrid_module import HybridModule

NUM_RUNS = 1000
WARMUP = 20

os.makedirs("results/csv", exist_ok=True)

times = []

# Warmup
for _ in range(WARMUP):
    h = HybridModule()
    h.generate_keys()

print("=" * 60)
print("HYBRID KEY GENERATION BENCHMARK")
print("=" * 60)

for i in range(NUM_RUNS):

    h = HybridModule()

    start = time.perf_counter_ns()

    h.generate_keys()

    end = time.perf_counter_ns()

    elapsed = (end - start) / 1_000_000

    times.append(elapsed)

    if (i + 1) % 100 == 0:
        print(f"Completed {i+1}/{NUM_RUNS}")

df = pd.DataFrame({

    "Run": range(1, NUM_RUNS + 1),

    "KeyGen_ms": times

})

df.to_csv(
    "results/csv/hybrid_keygen.csv",
    index=False
)

mean = statistics.mean(times)
median = statistics.median(times)
std = statistics.stdev(times)

margin = t.ppf(
    0.975,
    len(times)-1
) * (std / (len(times)**0.5))

print("\nRESULT")
print("-" * 60)
print("Mean :", mean)
print("Median :", median)
print("Std :", std)
print("95% CI :", mean-margin, mean+margin)
