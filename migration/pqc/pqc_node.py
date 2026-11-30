"""
PQC Blockchain Node
"""

from migration.pqc.pqc_user import PQCUser
from migration.core.transaction import MigrationTransaction


class PQCNode:

    def __init__(self, node_id):

        self.node_id = node_id

        # Node Type
        self.algorithm = "PQC"

        # Cryptographic User
        self.user = PQCUser()

    def create_transaction(self, receiver, amount=10):

        tx = MigrationTransaction(

            sender=self.node_id,

            receiver=receiver,

            amount=amount

        )

        # Sign Transaction
        self.user.sign(tx)

        return tx
