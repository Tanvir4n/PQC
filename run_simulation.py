import time
import os
import matplotlib.pyplot as plt

#from .block import Block
from hybrid_crypto import HybridUser
from blockchain.transaction import Transaction
from blockchain.blockchain import Blockchain
from benchmark.metrics import save_metrics


def run_simulation():

    # Initialize blockchain and users
    blockchain = Blockchain()
    alice = HybridUser()
    bob = HybridUser()

    results = []
    signing_times = []

    # Simulation loop
    for i in range(10):

        message = f"tx {i}".encode()

        # Measure signing time
        start_sign = time.time()
        signature = alice.sign_transaction(message)
        sign_time = time.time() - start_sign

        signing_times.append(sign_time)

        # Create transaction
        tx = Transaction(
            alice.address,
            bob.address,
            10,
            signature
        )

        blockchain.add_transaction(tx)

        print("Transaction created", i)
        print("Signing time:", sign_time)

        # Mine block when mempool >= 3
        if len(blockchain.mempool) >= 3:

            block = blockchain.mine_block()

            print("Block mined:", block.index)

            results.append([
                block.index,
                len(block.transactions),
                block.block_size()
            ])

    # Save CSV metrics
    os.makedirs("results", exist_ok=True)
    save_metrics("results/block_metrics.csv", results)

    # ==========================
    # 🔥 VISUALIZATION PART
    # ==========================

    os.makedirs("results/plots", exist_ok=True)

    # Extract data
    block_indices = [r[0] for r in results]
    tx_counts = [r[1] for r in results]
    block_sizes = [r[2] for r in results]

    # 📊 1. Transactions per Block
    plt.figure(figsize=(6, 4))
    plt.plot(block_indices, tx_counts, marker='o')
    plt.title("Transactions per Block")
    plt.xlabel("Block Index")
    plt.ylabel("Number of Transactions")
    plt.grid()

    plt.tight_layout()
    plt.savefig("results/plots/tx_per_block.png", dpi=300)
    plt.close()

    # 📊 2. Block Size
    plt.figure(figsize=(6, 4))
    plt.plot(block_indices, block_sizes, marker='o')
    plt.title("Block Size")
    plt.xlabel("Block Index")
    plt.ylabel("Size (bytes)")
    plt.grid()

    plt.tight_layout()
    plt.savefig("results/plots/block_size.png", dpi=300)
    plt.close()

    # 📊 3. Signing Time
    plt.figure(figsize=(6, 4))
    plt.plot(range(len(signing_times)), signing_times, marker='o')
    plt.title("Transaction Signing Time")
    plt.xlabel("Transaction Index")
    plt.ylabel("Time (seconds)")
    plt.grid()

    plt.tight_layout()   # ✅ FIX for label cut issue
    plt.savefig("results/plots/signing_time.png", dpi=300)
    plt.close()

    print("\n✅ Simulation Complete!")
    print("📁 CSV saved at: results/block_metrics.csv")
    print("📊 Plots saved in: results/plots/")


if __name__ == "__main__":
    run_simulation()
