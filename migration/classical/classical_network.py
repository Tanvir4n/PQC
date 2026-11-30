"""
Classical Blockchain Network

ECDSA
"""

import random
import time

from migration.classical.classical_node import ClassicalNode

from migration.core.blockchain import MigrationBlockchain


class ClassicalNetwork:

    def __init__(

        self,

        num_nodes=100

    ):

        self.nodes = [

            ClassicalNode(i)

            for i in range(num_nodes)

        ]

        self.blockchain = MigrationBlockchain()

    def simulate(

        self,

        transactions=1000,

        block_size=20

    ):

        tx_pool = []

        success = 0

        failed = 0

        sign_times = []

        verify_times = []

        block_times = []

        for _ in range(transactions):

            sender = random.choice(self.nodes)

            receiver = random.choice(self.nodes)

            while receiver.node_id == sender.node_id:

                receiver = random.choice(self.nodes)

            start = time.perf_counter_ns()

            tx = sender.create_transaction(

                receiver.node_id

            )

            end = time.perf_counter_ns()

            sign_times.append(

                (end-start)/1e6

            )

            start = time.perf_counter_ns()

            valid = sender.user.verify(tx)

            end = time.perf_counter_ns()

            verify_times.append(

                (end-start)/1e6

            )

            if valid:

                success += 1

                tx_pool.append(tx)

            else:

                failed += 1

            if len(tx_pool) == block_size:

                start = time.perf_counter_ns()

                self.blockchain.add_block(

                    tx_pool

                )

                end = time.perf_counter_ns()

                block_times.append(

                    (end-start)/1e6

                )

                tx_pool = []

        return {

            "success": success,

            "failed": failed,

            "blocks": len(

                self.blockchain.chain

            ),

            "sign": sign_times,

            "verify": verify_times,

            "block": block_times

        }
