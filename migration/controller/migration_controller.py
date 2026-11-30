"""
Migration Controller
Q1 Migration Framework

Author:
Md. Tanvir Hasan
"""

import random

from migration.classical.classical_node import ClassicalNode
from migration.hybrid.hybrid_node import HybridNode
from migration.pqc.pqc_node import PQCNode


class MigrationController:

    def __init__(self):

        self.nodes = []

    # --------------------------------------------------
    # Build Network
    # --------------------------------------------------

    def create_network(

        self,

        classical,

        hybrid,

        pqc

    ):

        self.nodes = []

        node_id = 0

        # Classical Nodes
        for _ in range(classical):

            self.nodes.append(

                ClassicalNode(node_id)

            )

            node_id += 1

        # Hybrid Nodes
        for _ in range(hybrid):

            self.nodes.append(

                HybridNode(node_id)

            )

            node_id += 1

        # PQC Nodes
        for _ in range(pqc):

            self.nodes.append(

                PQCNode(node_id)

            )

            node_id += 1

    # --------------------------------------------------
    # Sender
    # --------------------------------------------------

    def random_sender(self):

        return random.choice(

            self.nodes

        )

    # --------------------------------------------------
    # Receiver
    # --------------------------------------------------

    def random_receiver(self, sender):

        receiver = random.choice(

            self.nodes

        )

        while receiver.node_id == sender.node_id:

            receiver = random.choice(

                self.nodes

            )

        return receiver

    # --------------------------------------------------
    # Statistics
    # --------------------------------------------------

    def network_statistics(self):

        classical = 0

        hybrid = 0

        pqc = 0

        for node in self.nodes:

            if isinstance(

                node,

                ClassicalNode

            ):

                classical += 1

            elif isinstance(

                node,

                HybridNode

            ):

                hybrid += 1

            elif isinstance(

                node,

                PQCNode

            ):

                pqc += 1

        return {

            "Classical": classical,

            "Hybrid": hybrid,

            "PQC": pqc

        }
