"""
Basic EVM connectivity test
---------------------------

Tests the connection between the Python research framework
and the local Anvil Ethereum-compatible EVM.

Author:
Md. Tanvir Hasan
"""

# ============================================================
# Project Root
# ============================================================

import os
import sys

PROJECT_ROOT = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(
        0,
        PROJECT_ROOT
    )


# ============================================================
# EVM Client
# ============================================================

from evm.evm_client import EVMClient


# ============================================================
# Main
# ============================================================

def main():

    print()
    print("=" * 70)
    print("ANVIL EVM CONNECTION TEST")
    print("=" * 70)

    try:

        client = EVMClient()

        status = client.status()

        print()

        for key, value in status.items():

            print(
                f"{key:15}: {value}"
            )

        print()
        print("EVM connection successful.")
        print("=" * 70)

    except Exception as exc:

        print()
        print("EVM connection failed.")
        print(
            f"Error: {exc}"
        )
        print("=" * 70)

        raise


# ============================================================
# Entry Point
# ============================================================

if __name__ == "__main__":

    main()
