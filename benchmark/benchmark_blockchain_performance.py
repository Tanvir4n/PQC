"""
Blockchain Performance Benchmark
Measures:
    - TPS
    - Latency
    - Average Block Time
    - CPU Usage
    - Memory Usage

Author:
Hybrid PQC Blockchain
"""

import os
import sys
import time
import psutil
import pandas as pd

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.insert(0, PROJECT_ROOT)

from blockchain.transaction import Transaction
from blockchain.blockchain import Blockchain

OUTPUT_DIR = "results/csv"
os.makedirs(OUTPUT_DIR, exist_ok=True)

OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "blockchain_performance.csv"
)

TEST_CASES = [100, 500, 1000, 5000, 10000]

TX_PER_BLOCK = 10

results = []

print("="*70)
print("BLOCKCHAIN PERFORMANCE BENCHMARK")
print("="*70)

for TOTAL_TX in TEST_CASES:

    blockchain = Blockchain()

    transactions = []

    cpu_before = psutil.cpu_percent(interval=None)

    memory_before = psutil.Process().memory_info().rss / (1024*1024)

    start_total = time.perf_counter()

    block_times = []

    # Generate Transactions
    for i in range(TOTAL_TX):

        tx = Transaction(

            "Alice",

            "Bob",

            i

        )

        transactions.append(

            tx.serialize().decode()

        )

    # Create Blocks
    for i in range(0, TOTAL_TX, TX_PER_BLOCK):

        subset = transactions[i:i+TX_PER_BLOCK]

        block_start = time.perf_counter()

        blockchain.add_block(subset)

        block_end = time.perf_counter()

        block_times.append(

            block_end - block_start

        )

    end_total = time.perf_counter()

    cpu_after = psutil.cpu_percent(interval=None)

    memory_after = psutil.Process().memory_info().rss / (1024*1024)

    total_time = end_total - start_total

    tps = TOTAL_TX / total_time

    latency = total_time / TOTAL_TX

    avg_block_time = sum(block_times) / len(block_times)

    cpu_usage = cpu_after

    memory_usage = memory_after - memory_before

    results.append({

        "Transactions": TOTAL_TX,

        "TPS": tps,

        "Latency(ms)": latency * 1000,

        "Average Block Time(ms)": avg_block_time * 1000,

        "CPU Usage(%)": cpu_usage,

        "Memory(MB)": memory_usage

    })

    print(f"Completed {TOTAL_TX} Transactions")

df = pd.DataFrame(results)

df.to_csv(

    OUTPUT_FILE,

    index=False

)

print()

print("="*70)

print(df)

print()

print("CSV Saved ->", OUTPUT_FILE)
