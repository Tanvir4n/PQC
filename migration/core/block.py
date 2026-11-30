"""
Migration Block
"""

import hashlib
import json
import time


class MigrationBlock:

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

        self.hash = self.calculate_hash()

    def calculate_hash(self):

        block = {

            "index": self.index,

            "previous": self.previous_hash,

            "transactions":

                [

                    tx.sender

                    for tx in self.transactions

                ],

            "timestamp": self.timestamp

        }

        return hashlib.sha3_512(

            json.dumps(

                block,

                sort_keys=True

            ).encode()

        ).hexdigest()
