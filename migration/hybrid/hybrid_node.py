"""
Hybrid Blockchain Node
"""

from migration.hybrid.hybrid_user import HybridUser
from migration.core.transaction import MigrationTransaction


class HybridNode:

    def __init__(self, node_id):

        self.node_id = node_id

        # Node Type
        self.algorithm = "Hybrid"

        # Hybrid User
        self.user = HybridUser()

    def create_transaction(self, receiver, amount=10):

        tx = MigrationTransaction(

            sender=self.node_id,

            receiver=receiver,

            amount=amount

        )

        self.user.sign(tx)

        return tx
