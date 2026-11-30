"""
Hybrid Blockchain Network
"""

import random

from migration.hybrid.hybrid_node import HybridNode


class HybridNetwork:

    def __init__(

        self,

        num_nodes=100

    ):

        self.nodes = [

            HybridNode(i)

            for i in range(num_nodes)

        ]

    def simulate(

        self,

        transactions=1000

    ):

        success = 0

        failed = 0

        for _ in range(transactions):

            sender = random.choice(

                self.nodes

            )

            receiver = random.choice(

                self.nodes

            )

            message, signature = (

                sender.create_transaction()

            )

            valid = sender.user.verify_transaction(

                message,

                signature

            )

            if valid:

                success += 1

            else:

                failed += 1

        return success, failed
