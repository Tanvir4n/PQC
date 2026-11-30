import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import simpy
import random
import time
import matplotlib.pyplot as plt

from hybrid_crypto import HybridUser
from blockchain.transaction import Transaction
from blockchain.blockchain import Blockchain


# ==========================
# 🔥 PARAMETERS
# ==========================
NUM_NODES = 20
NETWORK_DELAY = (1, 5)
SIMULATION_TIME = 200
TX_PER_BLOCK = 3   # ✅ FIXED (important)

# ==========================
# 🔥 GLOBAL METRICS
# ==========================
sign_times = []
tx_creation_times = []
tx_receive_times = []
latencies = []
block_counts = {}
total_transactions = 0

# ✅ Shared blockchain (important for realism)
shared_blockchain = Blockchain()


class Node:

    def __init__(self, env, node_id):

        self.env = env
        self.node_id = node_id

        self.user = HybridUser()
        self.blockchain = shared_blockchain

        block_counts[self.node_id] = 0

    def create_transaction(self, receiver):

        global total_transactions

        message = f"tx from node {self.node_id}".encode()

        start = time.time()
        signature = self.user.sign_transaction(message)
        sign_time = time.time() - start

        sign_times.append(sign_time)

        tx = Transaction(
            self.user.address,
            receiver.user.address,
            10,
            signature
        )

        tx.timestamp = self.env.now  # store creation time

        tx_creation_times.append(self.env.now)

        total_transactions += 1

        print(
            f"[{self.env.now}] Node {self.node_id} created tx "
            f"(sign {sign_time:.4f}s)"
        )

        return tx

    def receive_transaction(self, tx):

        self.blockchain.add_transaction(tx)

        receive_time = self.env.now
        tx_receive_times.append(receive_time)

        latency = receive_time - tx.timestamp
        latencies.append(latency)

        print(
            f"[{self.env.now}] Node {self.node_id} received tx "
            f"(latency {latency})"
        )

        # mine block
        if len(self.blockchain.mempool) >= TX_PER_BLOCK:

            block = self.blockchain.mine_block()

            block_counts[self.node_id] += 1

            print(
                f"[{self.env.now}] Node {self.node_id} mined block {block.index}"
            )


def network(env, nodes):

    while True:

        sender = random.choice(nodes)
        receiver = random.choice(nodes)

        if sender == receiver:
            continue

        tx = sender.create_transaction(receiver)

        delay = random.randint(*NETWORK_DELAY)

        yield env.timeout(delay)

        receiver.receive_transaction(tx)


# ==========================
# 🔥 VISUALIZATION
# ==========================
def visualize():

    os.makedirs("results/network_plots", exist_ok=True)

    # 📊 1. Signing Time
    plt.figure(figsize=(6, 4))
    plt.plot(range(len(sign_times)), sign_times, marker='o')
    plt.title("Signing Time per Transaction")
    plt.xlabel("Transaction Index")
    plt.ylabel("Time (seconds)")
    plt.grid()
    plt.tight_layout()
    plt.savefig("results/network_plots/signing_time.png", dpi=300)
    plt.close()

    # 📊 2. Latency
    plt.figure(figsize=(6, 4))
    plt.plot(range(len(latencies)), latencies, marker='o')
    plt.title("Network Latency per Transaction")
    plt.xlabel("Transaction Index")
    plt.ylabel("Latency (simulation time)")
    plt.grid()
    plt.tight_layout()
    plt.savefig("results/network_plots/latency.png", dpi=300)
    plt.close()

    # 📊 3. TPS
    tps = total_transactions / SIMULATION_TIME

    plt.figure(figsize=(6, 4))
    plt.bar(["TPS"], [tps])
    plt.title("Throughput (Transactions per Second)")
    plt.ylabel("TPS")
    plt.tight_layout()
    plt.savefig("results/network_plots/tps.png", dpi=300)
    plt.close()

    # 📊 4. Mining Distribution
    nodes = list(block_counts.keys())
    blocks = list(block_counts.values())

    plt.figure(figsize=(6, 4))
    plt.bar(nodes, blocks)
    plt.title("Blocks Mined per Node")
    plt.xlabel("Node ID")
    plt.ylabel("Blocks")
    plt.grid()
    plt.tight_layout()
    plt.savefig("results/network_plots/block_distribution.png", dpi=300)
    plt.close()

    print("\n📊 Visualization saved in results/network_plots/")


# ==========================
# 🔥 RUN
# ==========================
def run_network():

    env = simpy.Environment()

    nodes = [Node(env, i) for i in range(NUM_NODES)]

    env.process(network(env, nodes))

    env.run(until=SIMULATION_TIME)

    print("\n===== SUMMARY =====")
    print("Total Transactions:", total_transactions)
    print("TPS:", total_transactions / SIMULATION_TIME)
    print("Avg Latency:", sum(latencies) / len(latencies))

    visualize()


if __name__ == "__main__":
    run_network()
