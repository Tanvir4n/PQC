"""
Migration Compatibility Engine

Classical  -> ECDSA
Hybrid     -> ECDSA + ML-DSA-65
PQC        -> ML-DSA-65
"""


class CompatibilityEngine:

    def __init__(self):

        self.matrix = {

            ("Classical", "Classical"): True,

            ("Classical", "Hybrid"): True,

            ("Classical", "PQC"): False,

            ("Hybrid", "Classical"): False,

            ("Hybrid", "Hybrid"): True,

            ("Hybrid", "PQC"): True,

            ("PQC", "Classical"): False,

            ("PQC", "Hybrid"): True,

            ("PQC", "PQC"): True,

        }

    def compatible(

        self,

        sender,

        receiver

    ):

        return self.matrix.get(

            (sender, receiver),

            False

        )
