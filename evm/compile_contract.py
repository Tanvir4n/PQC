"""
Compile HybridAuth.sol

Author:
Md. Tanvir Hasan
"""

import json
import os

from solcx import (
    compile_standard,
    install_solc,
    set_solc_version
)


SOLC_VERSION = "0.8.28"

CONTRACT_PATH = (
    "evm/contracts/HybridAuth.sol"
)

OUTPUT_PATH = (
    "evm/HybridAuth_compiled.json"
)


def main():

    print("=" * 70)
    print("Compiling HybridAuth.sol")
    print("=" * 70)

    install_solc(
        SOLC_VERSION
    )

    set_solc_version(
        SOLC_VERSION
    )

    with open(
        CONTRACT_PATH,
        "r",
        encoding="utf-8"
    ) as file:

        source = file.read()

    compiled = compile_standard(
        {
            "language": "Solidity",

            "sources": {
                "HybridAuth.sol": {
                    "content": source
                }
            },

            "settings": {
                "optimizer": {
                    "enabled": True,
                    "runs": 200
                },

                "outputSelection": {
                    "*": {
                        "*": [
                            "abi",
                            "evm.bytecode"
                        ]
                    }
                }
            }
        },

        solc_version=SOLC_VERSION
    )

    os.makedirs(
        "evm",
        exist_ok=True
    )

    with open(
        OUTPUT_PATH,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            compiled,
            file,
            indent=2
        )

    bytecode = compiled[
        "contracts"
    ][
        "HybridAuth.sol"
    ][
        "HybridAuth"
    ][
        "evm"
    ][
        "bytecode"
    ][
        "object"
    ]

    abi = compiled[
        "contracts"
    ][
        "HybridAuth.sol"
    ][
        "HybridAuth"
    ][
        "abi"
    ]

    print()
    print("Compilation successful.")
    print(
        f"ABI entries      : {len(abi)}"
    )
    print(
        f"Bytecode bytes   : {len(bytecode) // 2}"
    )
    print(
        f"Output            : {OUTPUT_PATH}"
    )
    print("=" * 70)


if __name__ == "__main__":

    main()
