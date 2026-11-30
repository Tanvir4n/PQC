"""
Classical Blockchain Node
"""

from migration.classical.classical_user import ClassicalUser
from migration.core.transaction import MigrationTransaction


class ClassicalNode:

    def __init__(self, node_id):

        self.node_id = node_id

        self.algorithm = "Classical"

        self.user = ClassicalUser(node_id)

    def create_transaction(self, receiver, amount=10):

        tx = MigrationTransaction(
            sender=self.node_id,
            receiver=receiver,
            amount=amount
        )

        self.user.sign(tx)

        return tx
