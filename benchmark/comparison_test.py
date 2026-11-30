import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import time
import csv

from hybrid_crypto import HybridUser
from ecdsa import SigningKey, SECP256k1


NUM_TEST = 100


def classical_test():

    sk = SigningKey.generate(curve=SECP256k1)

    message = b"classical tx"

    times = []

    for _ in range(NUM_TEST):

        start = time.time()

        sk.sign(message)

        times.append(time.time() - start)

    return sum(times) / len(times)


def hybrid_test():

    user = HybridUser()

    message = b"hybrid tx"

    times = []

    for _ in range(NUM_TEST):

        start = time.time()

        user.sign_transaction(message)

        times.append(time.time() - start)

    return sum(times) / len(times)


def run():

    classical_time = classical_test()
    hybrid_time = hybrid_test()

    print("\nComparison Results")
    print("-------------------")

    print("Classical sign:", classical_time)
    print("Hybrid sign:", hybrid_time)

    with open("results/comparison.csv","w") as f:

        writer = csv.writer(f)

        writer.writerow(["type","time"])
        writer.writerow(["classical",classical_time])
        writer.writerow(["hybrid",hybrid_time])


if __name__ == "__main__":

    run()
