"""
Hybrid Blockchain User

ECDSA + ML-DSA-65
"""

import os
import sys

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../..")
)

sys.path.insert(0, PROJECT_ROOT)

from crypto.hybrid_module import HybridModule


class HybridUser:

    def __init__(self):

        self.crypto = HybridModule()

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
