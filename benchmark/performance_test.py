import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import time
import csv

from hybrid_crypto import HybridUser


NUM_TRANSACTIONS = 100


def benchmark():

    user1 = HybridUser()
    user2 = HybridUser()

    signing_times = []
    verification_times = []

    message = b"benchmark transaction"

    for i in range(NUM_TRANSACTIONS):

        # signing
        start_sign = time.time()

        signature = user1.sign_transaction(message)

        sign_time = time.time() - start_sign

        signing_times.append(sign_time)

        # verification
        start_verify = time.time()

        valid = user1.verify_transaction(message, signature)

        verify_time = time.time() - start_verify

        verification_times.append(verify_time)

    avg_sign = sum(signing_times) / len(signing_times)
    avg_verify = sum(verification_times) / len(verification_times)

    print("\nBenchmark Results")
    print("------------------")

    print("Transactions tested:", NUM_TRANSACTIONS)
    print("Average signing time:", avg_sign)
    print("Average verification time:", avg_verify)

    sig_size = len(signature["sig_classical"]) + len(signature["sig_pqc"])

    print("Hybrid signature size:", sig_size, "bytes")

    with open("results/performance.csv", "w") as f:

        writer = csv.writer(f)

        writer.writerow(["metric", "value"])

        writer.writerow(["avg_sign_time", avg_sign])
        writer.writerow(["avg_verify_time", avg_verify])
        writer.writerow(["signature_size", sig_size])


if __name__ == "__main__":

    benchmark()
