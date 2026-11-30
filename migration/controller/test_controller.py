"""
Test Migration Controller
"""

import os
import sys

# -------------------------------------------------------
# Add Project Root to Python Path
# -------------------------------------------------------

PROJECT_ROOT = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../.."
    )
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# -------------------------------------------------------

from migration.controller.migration_controller import MigrationController
from migration.controller.phases import PHASES


def main():

    controller = MigrationController()

    for phase in PHASES:

        controller.create_network(

            classical=phase["classical"],
            hybrid=phase["hybrid"],
            pqc=phase["pqc"]

        )

        print("=" * 60)
        print(phase["name"])
        print("=" * 60)

        stats = controller.network_statistics()

        print("Classical :", stats["Classical"])
        print("Hybrid    :", stats["Hybrid"])
        print("PQC       :", stats["PQC"])
        print()


if __name__ == "__main__":

    main()
