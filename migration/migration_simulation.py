import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import random
import time

from hybrid_crypto import HybridUser


NUM_NODES = 10


class Node:

    def __init__(self, node_id, mode):

        self.node_id = node_id
        self.mode = mode

        self.user = HybridUser()

    def create_transaction(self):

        message = f"tx from node {self.node_id}".encode()

        signature = self.user.sign_transaction(message)

        return message, signature


def verify_transaction(node, message, signature):

    if node.mode == "classical":

        return True

    elif node.mode == "hybrid":

        return node.user.verify_transaction(message, signature)

    elif node.mode == "pqc":

        return node.user.verify_transaction(message, signature)

    return False


def run_simulation(mode):

    print("\nRunning mode:", mode)

    nodes = []

    for i in range(NUM_NODES):

        node = Node(i, mode)

        nodes.append(node)

    successes = 0

    for i in range(20):

        sender = random.choice(nodes)

        receiver = random.choice(nodes)

        message, signature = sender.create_transaction()

        valid = verify_transaction(receiver, message, signature)

        if valid:

            successes += 1

    print("Valid transactions:", successes)


def main():

    run_simulation("classical")

    run_simulation("hybrid")

    run_simulation("pqc")


if __name__ == "__main__":

    main()
