"""
Quantum Secure Transaction
"""

import hashlib
import json
import time


class Transaction:

    def __init__(

        self,

        sender,

        receiver,

        amount

    ):

        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.timestamp = time.time()

    def serialize(self):

        return json.dumps(

            {

                "sender": self.sender,

                "receiver": self.receiver,

                "amount": self.amount,

                "timestamp": self.timestamp

            },

            sort_keys=True

        ).encode()

    def transaction_hash(self):

        return hashlib.sha3_512(

            self.serialize()

        ).hexdigest()
