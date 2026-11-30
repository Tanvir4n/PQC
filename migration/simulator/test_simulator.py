import os
import sys

PROJECT_ROOT = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../.."
    )
)

sys.path.insert(0, PROJECT_ROOT)

from migration.controller.migration_controller import MigrationController
from migration.controller.phases import PHASES
from migration.simulator.transaction_simulator import TransactionSimulator

controller = MigrationController()

for phase in PHASES:

    controller.create_network(

        classical=phase["classical"],

        hybrid=phase["hybrid"],

        pqc=phase["pqc"]

    )

    simulator = TransactionSimulator(

        controller

    )

    result = simulator.run(

        transactions=1000

    )

    print("=" * 70)

    print(phase["name"])

    print("=" * 70)

    print(

        "Compatibility Rate :",

        round(

            result["compatibility_rate"],

            2

        ),

        "%"

    )

    print(

        "Success Rate :",

        round(

            result["success_rate"],

            2

        ),

        "%"

    )

    print(

        "Average Sign :",

        round(

            result["avg_sign"],

            4

        ),

        "ms"

    )

    print(

        "Average Verify :",

        round(

            result["avg_verify"],

            4

        ),

        "ms"

    )

    print(

        "Average Latency :",

        round(

            result["avg_latency"],

            4

        ),

        "ms"

    )

    print(

        "TPS :",

        round(

            result["TPS"],

            2

        )

    )

    print(

        "Network Latency :",

        round(

            result["Latency"],

            4

        ),

        "ms"

    )

    print()
