"""
Benchmark
ML-DSA-65 Blockchain
"""

import os
import sys
import time
import statistics

import pandas as pd
import psutil

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../..")
)

sys.path.insert(0, PROJECT_ROOT)

from migration.pqc.pqc_network import PQCNetwork

RUNS = 100

network = PQCNetwork(

    num_nodes=100

)

times = []

cpu = []

memory = []

print("=" * 60)
print("PQC BLOCKCHAIN BENCHMARK")
print("=" * 60)

process = psutil.Process()

for i in range(RUNS):

    start = time.perf_counter_ns()

    success, failed = network.simulate(

        transactions=1000

    )

    end = time.perf_counter_ns()

    elapsed = (end - start) / 1e6

    times.append(elapsed)

    cpu.append(

        psutil.cpu_percent()

    )

    memory.append(

        process.memory_info().rss / (1024 * 1024)

    )

    if (i + 1) % 10 == 0:

        print(f"Completed {i+1}/{RUNS}")

os.makedirs(

    "results/migration",

    exist_ok=True

)

df = pd.DataFrame({

    "Run": range(1, RUNS + 1),

    "Execution(ms)": times,

    "CPU(%)": cpu,

    "Memory(MB)": memory

})

df.to_csv(

    "results/migration/pqc.csv",

    index=False

)

mean = statistics.mean(times)
std = statistics.stdev(times)

ci = 1.96 * std / (RUNS ** 0.5)

print()
print("=" * 60)
print("RESULT")
print("=" * 60)

print("Runs      :", RUNS)
print("Mean      :", round(mean, 4), "ms")
print("Std Dev   :", round(std, 4))
print("Minimum   :", round(min(times), 4), "ms")
print("Maximum   :", round(max(times), 4), "ms")
print("95% CI    : [{:.4f}, {:.4f}]".format(
    mean - ci,
    mean + ci
))

print()

print("CPU Mean      :", round(statistics.mean(cpu), 2), "%")
print("Memory Mean   :", round(statistics.mean(memory), 2), "MB")

print()

print("Success :", success)
print("Failed  :", failed)

print()

print("CSV Saved -> results/migration/pqc.csv")
