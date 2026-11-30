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

NUM_TRANSACTIONS = 1000
TX_PER_BLOCK = 10

bc = Blockchain()

transactions = []

start_total = time.perf_counter()

cpu_before = psutil.cpu_percent()

mem_before = psutil.virtual_memory().used

block_times = []

for i in range(NUM_TRANSACTIONS):

    tx = Transaction(

        "Alice",

        "Bob",

        i

    )

    transactions.append(tx.serialize().decode())

for i in range(0, NUM_TRANSACTIONS, TX_PER_BLOCK):

    subset = transactions[i:i+TX_PER_BLOCK]

    start = time.perf_counter()

    bc.add_block(subset)

    end = time.perf_counter()

    block_times.append(end-start)

cpu_after = psutil.cpu_percent()

mem_after = psutil.virtual_memory().used

end_total = time.perf_counter()

total_time = end_total-start_total

tps = NUM_TRANSACTIONS / total_time

latency = total_time / NUM_TRANSACTIONS

throughput = (
    NUM_TRANSACTIONS /
    total_time
)

df = pd.DataFrame({

    "Total Transactions":[NUM_TRANSACTIONS],

    "Blocks":[len(block_times)],

    "Total Time":[total_time],

    "TPS":[tps],

    "Latency":[latency],

    "Throughput":[throughput],

    "Average Block Time":[

        sum(block_times)/len(block_times)

    ],

    "CPU Before":[cpu_before],

    "CPU After":[cpu_after],

    "Memory Before":[mem_before],

    "Memory After":[mem_after]

})

os.makedirs(

    "results/csv",

    exist_ok=True

)

df.to_csv(

    "results/csv/blockchain_performance.csv",

    index=False

)

print("="*60)

print("BLOCKCHAIN PERFORMANCE")

print("="*60)

print(df)
