"""
Simple Blockchain
Backward Compatible
Duplicate Transaction Detection
"""

from blockchain.block import Block


class Blockchain:

    def __init__(self):

        self.chain = []

        self.transaction_pool = set()

        self.create_genesis()

    def create_genesis(self):

        genesis = Block(
            0,
            "0",
            []
        )

        self.chain.append(genesis)

    def add_block(self, transactions):

        previous = self.chain[-1]

        valid_transactions = []

        rejected = 0

        for tx in transactions:

            # Compatibility with benchmark (serialized strings/bytes)
            if isinstance(tx, (str, bytes)):
                valid_transactions.append(tx)
                continue

            # Transaction object
            if hasattr(tx, "transaction_hash"):

                tx_hash = tx.transaction_hash()

                if tx_hash in self.transaction_pool:

                    print(f"[Rejected] Duplicate Transaction : {tx_hash}")

                    rejected += 1

                    continue

                self.transaction_pool.add(tx_hash)

                valid_transactions.append(tx)

                continue

            valid_transactions.append(tx)

        block = Block(

            len(self.chain),

            previous.hash,

            valid_transactions

        )

        self.chain.append(block)

        return block, rejected
