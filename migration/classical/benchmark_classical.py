"""
Q1 Classical Blockchain Benchmark
"""

import os
import sys
import time
import statistics
import psutil
import pandas as pd

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../..")
)

sys.path.insert(0, PROJECT_ROOT)

from migration.classical.classical_network import ClassicalNetwork

RUNS = 100

TRANSACTIONS = 1000

network = ClassicalNetwork(

    num_nodes=100

)

process = psutil.Process()

results = []

print("="*70)
print("CLASSICAL BLOCKCHAIN MIGRATION BENCHMARK")
print("="*70)

for i in range(RUNS):

    start = time.perf_counter_ns()

    out = network.simulate(

        transactions=TRANSACTIONS

    )

    end = time.perf_counter_ns()

    total = (end-start)/1e6

    latency = total/TRANSACTIONS

    tps = TRANSACTIONS/(total/1000)

    cpu = psutil.cpu_percent()

    mem = process.memory_info().rss/(1024*1024)

    avg_block = statistics.mean(

        out["block"]

    )

    results.append({

        "Execution(ms)": total,

        "TPS": tps,

        "Latency(ms)": latency,

        "Block(ms)": avg_block,

        "CPU": cpu,

        "Memory": mem

    })

    if (i+1)%10==0:

        print(

            f"Completed {i+1}/{RUNS}"

        )

df = pd.DataFrame(results)

os.makedirs(

    "results/migration",

    exist_ok=True

)

df.to_csv(

    "results/migration/classical.csv",

    index=False

)

print()

print(df.mean())

print()

print("CSV Saved -> results/migration/classical.csv")
