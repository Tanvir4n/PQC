"""
Migration Blockchain
"""

from migration.core.block import MigrationBlock


class MigrationBlockchain:

    def __init__(self):

        self.chain = []

        self.create_genesis()

    def create_genesis(self):

        genesis = MigrationBlock(

            0,

            "0",

            []

        )

        self.chain.append(genesis)

    def add_block(

        self,

        transactions

    ):

        previous = self.chain[-1]

        block = MigrationBlock(

            len(self.chain),

            previous.hash,

            transactions

        )

        self.chain.append(block)

        return block
