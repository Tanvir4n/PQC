"""
Blockchain Block
"""

import hashlib
import json
import time


class Block:

    def __init__(

        self,

        index,

        previous_hash,

        transactions

    ):

        self.index = index

        self.previous_hash = previous_hash

        self.transactions = transactions

        self.timestamp = time.time()

        self.nonce = 0

        self.hash = self.calculate_hash()

    def calculate_hash(self):

        block_string = json.dumps(

            {

                "index": self.index,

                "previous_hash": self.previous_hash,

                "transactions": self.transactions,

                "timestamp": self.timestamp,

                "nonce": self.nonce

            },

            sort_keys=True,

            default=str

        )

        return hashlib.sha3_512(

            block_string.encode()

        ).hexdigest()
