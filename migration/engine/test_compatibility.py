import os
import sys

PROJECT_ROOT = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../.."
    )
)

sys.path.insert(0, PROJECT_ROOT)

from migration.engine.compatibility import CompatibilityEngine

engine = CompatibilityEngine()

algorithms = [

    "Classical",

    "Hybrid",

    "PQC"

]

print("=" * 60)
print("COMPATIBILITY MATRIX")
print("=" * 60)

for sender in algorithms:

    for receiver in algorithms:

        print(

            f"{sender:12} -> {receiver:12} :",

            engine.compatible(

                sender,

                receiver

            )

        )
