import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import time
import csv
import statistics

from hybrid_crypto import HybridUser
from ecdsa import SigningKey, SECP256k1


NUM_TEST = 1000


def classical_test():

    sk = SigningKey.generate(curve=SECP256k1)
    vk = sk.get_verifying_key()

    message = b"classical tx"

    sign_times = []
    verify_times = []

    for _ in range(NUM_TEST):

        start = time.time()
        sig = sk.sign(message)
        sign_times.append(time.time() - start)

        start = time.time()
        vk.verify(sig, message)
        verify_times.append(time.time() - start)

    return sign_times, verify_times


def hybrid_test():

    user = HybridUser()
    message = b"hybrid tx"

    sign_times = []
    verify_times = []

    for _ in range(NUM_TEST):

        start = time.time()
        sig = user.sign_transaction(message)
        sign_times.append(time.time() - start)

        start = time.time()
        user.verify_transaction(message, sig)
        verify_times.append(time.time() - start)

    return sign_times, verify_times


def run():

    c_sign, c_verify = classical_test()
    h_sign, h_verify = hybrid_test()

    classical_sign_avg = statistics.mean(c_sign)
    hybrid_sign_avg = statistics.mean(h_sign)

    classical_verify_avg = statistics.mean(c_verify)
    hybrid_verify_avg = statistics.mean(h_verify)

    # save results to CSV
    os.makedirs("results", exist_ok=True)

    with open("results/full_comparison.csv", "w", newline="") as f:

        writer = csv.writer(f)

        writer.writerow(["metric", "classical", "hybrid"])
        writer.writerow(["sign_avg", classical_sign_avg, hybrid_sign_avg])
        writer.writerow(["verify_avg", classical_verify_avg, hybrid_verify_avg])

    # print results in terminal
    print("\nComparison Results")
    print("------------------")
    print(f"Classical Signing Avg: {classical_sign_avg:.5f}")
    print(f"Hybrid Signing Avg: {hybrid_sign_avg:.5f}")
    print(f"Classical Verify Avg: {classical_verify_avg:.5f}")
    print(f"Hybrid Verify Avg: {hybrid_verify_avg:.5f}")


if __name__ == "__main__":
    run()
