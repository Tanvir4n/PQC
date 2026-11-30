"""
Migration Transaction
Q1 Framework
"""

import hashlib
import json
import time


class MigrationTransaction:

    def __init__(

        self,

        sender,

        receiver,

        amount=1

    ):

        self.sender = sender

        self.receiver = receiver

        self.amount = amount

        self.timestamp = time.time()

        self.signature = None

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

    def hash(self):

        return hashlib.sha3_512(

            self.serialize()

        ).digest()
