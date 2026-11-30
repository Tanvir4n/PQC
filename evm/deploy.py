"""
Deploy HybridAuth to the local Anvil EVM.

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
# Standard Libraries
# ============================================================

import csv
from datetime import datetime


# ============================================================
# EVM Client
# ============================================================

from evm.evm_client import EVMClient


# ============================================================
# Output
# ============================================================

OUTPUT_FILE = (
    "results/evm/deployment.csv"
)


# ============================================================
# Main
# ============================================================

def main():

    # --------------------------------------------------------
    # Create output directory
    # --------------------------------------------------------

    os.makedirs(
        "results/evm",
        exist_ok=True
    )

    # --------------------------------------------------------
    # Connect to Anvil
    # --------------------------------------------------------

    client = EVMClient()

    print()
    print("=" * 70)
    print("HYBRIDAUTH DEPLOYMENT")
    print("=" * 70)

    print(
        "Connected:",
        client.w3.is_connected()
    )

    print(
        "Chain ID:",
        client.w3.eth.chain_id
    )

    print(
        "Current Block:",
        client.w3.eth.block_number
    )

    print(
        "Deployer:",
        client.account
    )

    # --------------------------------------------------------
    # Record initial block
    # --------------------------------------------------------

    start_block = (
        client.w3.eth.block_number
    )

    # --------------------------------------------------------
    # Deploy contract
    # --------------------------------------------------------

    print()
    print("Deploying HybridAuth...")

    receipt = client.deploy()

    # --------------------------------------------------------
    # Deployment information
    # --------------------------------------------------------

    print()
    print("-" * 70)

    print(
        "Contract Address:",
        receipt.contractAddress
    )

    print(
        "Deployment TX:",
        receipt.transactionHash.hex()
    )

    print(
        "Block:",
        receipt.blockNumber
    )

    print(
        "Gas Used:",
        receipt.gasUsed
    )

    print(
        "Status:",
        receipt.status
    )

    print("-" * 70)

    # --------------------------------------------------------
    # Save deployment result
    # --------------------------------------------------------

    row = {

        "timestamp":
            datetime.now().isoformat(),

        "chain_id":
            client.w3.eth.chain_id,

        "deployer":
            client.account,

        "contract_address":
            receipt.contractAddress,

        "deployment_tx":
            receipt.transactionHash.hex(),

        "deployment_block":
            receipt.blockNumber,

        "gas_used":
            receipt.gasUsed,

        "status":
            receipt.status,

        "initial_block":
            start_block
    }

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=row.keys()
        )

        writer.writeheader()

        writer.writerow(row)

    # --------------------------------------------------------
    # Final message
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("DEPLOYMENT SUCCESSFUL")
    print("=" * 70)

    print(
        "Results saved to:",
        OUTPUT_FILE
    )

    print("=" * 70)
    print()


# ============================================================
# Entry Point
# ============================================================

if __name__ == "__main__":

    main()
