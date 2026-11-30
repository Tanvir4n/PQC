"""
Classical Blockchain User

ECDSA Only
"""

import os
import sys

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../..")
)

sys.path.insert(0, PROJECT_ROOT)

from crypto.ecdsa_module import ECDSAModule


class ClassicalUser:

    def __init__(self, node_id):

        self.node_id = node_id

        self.crypto = ECDSAModule()

        self.crypto.generate_keys()

    def sign(self, transaction):

        digest = transaction.hash()

        signature = self.crypto.sign(digest)

        transaction.signature = signature

        return signature

    def verify(self, transaction):

        digest = transaction.hash()

        return self.crypto.verify(

            digest,

            transaction.signature

        )

    def public_key(self):

        return self.crypto.public_key
