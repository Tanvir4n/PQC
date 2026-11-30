"""
EVM Client
----------

Web3.py client for interacting with a local Anvil
Ethereum-compatible EVM.

Provides:
    - Anvil connection
    - Contract deployment
    - Contract interaction
    - Hybrid transaction submission
    - Transaction receipt handling

Author:
Md. Tanvir Hasan
"""

import os
import json
import sys
import time


# ============================================================
# PROJECT ROOT
# ============================================================

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


# ============================================================
# WEB3
# ============================================================

from web3 import Web3


# ============================================================
# CONFIGURATION
# ============================================================

RPC_URL = "http://127.0.0.1:8545"

COMPILED_CONTRACT = os.path.join(
    PROJECT_ROOT,
    "evm",
    "HybridAuth_compiled.json"
)


# ============================================================
# EVM CLIENT
# ============================================================

class EVMClient:

    def __init__(self, rpc_url=RPC_URL):

        # ----------------------------------------------------
        # Connect to Anvil
        # ----------------------------------------------------

        self.rpc_url = rpc_url

        self.w3 = Web3(
            Web3.HTTPProvider(self.rpc_url)
        )

        if not self.w3.is_connected():

            raise ConnectionError(
                f"Could not connect to EVM at {self.rpc_url}"
            )


        # ----------------------------------------------------
        # Load first Anvil account
        # ----------------------------------------------------

        accounts = self.w3.eth.accounts

        if not accounts:

            raise RuntimeError(
                "No Ethereum accounts available."
            )

        self.account = accounts[0]


        # ----------------------------------------------------
        # Contract variables
        # ----------------------------------------------------

        self.contract_address = None
        self.contract = None

        self.abi = None
        self.bytecode = None


        # ----------------------------------------------------
        # Load compiled contract
        # ----------------------------------------------------

        self._load_compiled_contract()


    # ========================================================
    # LOAD COMPILED CONTRACT
    # ========================================================

    def _load_compiled_contract(self):

        if not os.path.exists(COMPILED_CONTRACT):

            raise FileNotFoundError(
                "Compiled contract not found:\n"
                f"{COMPILED_CONTRACT}\n\n"
                "Compile HybridAuth.sol first."
            )


        with open(
            COMPILED_CONTRACT,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)


        # ----------------------------------------------------
        # Support our compile_contract.py output
        # ----------------------------------------------------

        if "abi" in data and "bytecode" in data:

            self.abi = data["abi"]
            self.bytecode = data["bytecode"]


        # ----------------------------------------------------
        # Support Solidity standard JSON output
        # ----------------------------------------------------

        elif "contracts" in data:

            contract_data = (
                data["contracts"]
                .get("HybridAuth.sol", {})
                .get("HybridAuth")
            )

            if contract_data is None:

                # Search recursively for HybridAuth
                contract_data = None

                for filename, contracts in data[
                    "contracts"
                ].items():

                    if "HybridAuth" in contracts:

                        contract_data = contracts[
                            "HybridAuth"
                        ]

                        break


            if contract_data is None:

                raise RuntimeError(
                    "HybridAuth contract not found "
                    "inside compiled JSON."
                )


            self.abi = contract_data["abi"]

            bytecode_object = (
                contract_data["evm"]["bytecode"]["object"]
            )

            self.bytecode = bytecode_object


        else:

            raise RuntimeError(
                "Unsupported compiled contract format."
            )


        # ----------------------------------------------------
        # Validate bytecode
        # ----------------------------------------------------

        if not self.bytecode:

            raise RuntimeError(
                "Contract bytecode is empty."
            )


        # Make sure bytecode has 0x prefix
        if not self.bytecode.startswith("0x"):

            self.bytecode = "0x" + self.bytecode


    # ========================================================
    # DEPLOY CONTRACT
    # ========================================================

    def deploy_contract(self):

        print()
        print("Deploying HybridAuth contract...")

        contract = self.w3.eth.contract(
            abi=self.abi,
            bytecode=self.bytecode
        )


        # ----------------------------------------------------
        # Get Ethereum transaction nonce
        # ----------------------------------------------------

        account_nonce = (
            self.w3.eth.get_transaction_count(
                self.account
            )
        )


        # ----------------------------------------------------
        # Build deployment transaction
        # ----------------------------------------------------

        transaction = contract.constructor().build_transaction(
            {
                "from": self.account,
                "nonce": account_nonce,
                "gas": 2_000_000,
                "gasPrice": self.w3.eth.gas_price,
                "chainId": self.w3.eth.chain_id
            }
        )


        # ----------------------------------------------------
        # Send deployment transaction
        # ----------------------------------------------------

        tx_hash = self.w3.eth.send_transaction(
            transaction
        )


        # ----------------------------------------------------
        # Wait for receipt
        # ----------------------------------------------------

        start_time = time.perf_counter()

        receipt = self.w3.eth.wait_for_transaction_receipt(
            tx_hash
        )

        end_time = time.perf_counter()


        # ----------------------------------------------------
        # Check deployment status
        # ----------------------------------------------------

        if receipt.status != 1:

            raise RuntimeError(
                "Contract deployment transaction failed."
            )


        # ----------------------------------------------------
        # Save deployed contract
        # ----------------------------------------------------

        self.contract_address = (
            receipt.contractAddress
        )

        self.contract = self.w3.eth.contract(
            address=self.contract_address,
            abi=self.abi
        )


        deployment_time_ms = (
            end_time - start_time
        ) * 1000


        # ----------------------------------------------------
        # Return deployment information
        # ----------------------------------------------------

        return {

            "tx_hash": tx_hash.hex(),

            "contract_address":
                self.contract_address,

            "block_number":
                receipt.blockNumber,

            "gas_used":
                receipt.gasUsed,

            "status":
                receipt.status,

            "deployment_time_ms":
                deployment_time_ms
        }


    # ========================================================
    # SUBMIT HYBRID TRANSACTION
    # ========================================================

    def submit_transaction(
        self,
        receiver,
        amount,
        tx_nonce,
        transaction_id,
        ecdsa_valid,
        ml_dsa_valid
    ):

        if self.contract is None:

            raise RuntimeError(
                "Contract is not deployed."
            )


        # ----------------------------------------------------
        # Convert transaction ID
        # ----------------------------------------------------

        if isinstance(transaction_id, bytes):

            transaction_id_bytes = transaction_id

        else:

            transaction_id_bytes = bytes(
                transaction_id
            )


        # Solidity bytes32 requires exactly 32 bytes
        if len(transaction_id_bytes) != 32:

            raise ValueError(
                "transaction_id must be exactly 32 bytes."
            )


        # ----------------------------------------------------
        # Ethereum transaction nonce
        # ----------------------------------------------------

        eth_nonce = (
            self.w3.eth.get_transaction_count(
                self.account,
                "pending"
            )
        )


        # ----------------------------------------------------
        # Build contract call
        # ----------------------------------------------------

        contract_function = (
            self.contract.functions.submitTransaction(
                receiver,
                amount,
                tx_nonce,
                transaction_id_bytes,
                ecdsa_valid,
                ml_dsa_valid
            )
        )


        # ----------------------------------------------------
        # Estimate gas
        #
        # If the contract would revert, gas estimation may
        # fail. We catch that and return REJECTED.
        # ----------------------------------------------------

        try:

            estimated_gas = (
                contract_function.estimate_gas(
                    {
                        "from": self.account
                    }
                )
            )

            gas_limit = int(
                estimated_gas * 1.20
            )

        except Exception as e:

            return {

                "accepted": False,

                "tx_hash": None,

                "block_number": None,

                "gas_used": None,

                "status": 0,

                "latency_ms": 0.0,

                "error": str(e)
            }


        # ----------------------------------------------------
        # Build transaction
        # ----------------------------------------------------

        transaction = contract_function.build_transaction(
            {
                "from": self.account,

                "nonce": eth_nonce,

                "gas": gas_limit,

                "gasPrice":
                    self.w3.eth.gas_price,

                "chainId":
                    self.w3.eth.chain_id
            }
        )


        # ----------------------------------------------------
        # Send transaction
        # ----------------------------------------------------

        start_time = time.perf_counter()

        try:

            tx_hash = self.w3.eth.send_transaction(
                transaction
            )

            receipt = (
                self.w3.eth.wait_for_transaction_receipt(
                    tx_hash
                )
            )

        except Exception as e:

            end_time = time.perf_counter()

            return {

                "accepted": False,

                "tx_hash": None,

                "block_number": None,

                "gas_used": None,

                "status": 0,

                "latency_ms":
                    (end_time - start_time) * 1000,

                "error": str(e)
            }


        end_time = time.perf_counter()


        # ----------------------------------------------------
        # IMPORTANT:
        #
        # Ethereum receipt status:
        #
        # 1 = successful execution
        # 0 = reverted execution
        #
        # Do NOT consider a mined transaction accepted
        # merely because it has a transaction hash.
        # ----------------------------------------------------

        accepted = (
            receipt.status == 1
        )


        # ----------------------------------------------------
        # Return result
        # ----------------------------------------------------

        return {

            "accepted":
                accepted,

            "tx_hash":
                tx_hash.hex(),

            "block_number":
                receipt.blockNumber,

            "gas_used":
                receipt.gasUsed,

            "status":
                receipt.status,

            "latency_ms":
                (end_time - start_time) * 1000,

            "error":
                None if accepted
                else "Transaction reverted"
        }


    # ========================================================
    # GET CONTRACT NONCE
    # ========================================================

    def get_contract_nonce(self):

        if self.contract is None:

            raise RuntimeError(
                "Contract is not deployed."
            )

        return self.contract.functions.nonce(
            self.account
        ).call()


    # ========================================================
    # CHECK PROCESSED TRANSACTION
    # ========================================================

    def is_transaction_processed(
        self,
        transaction_id
    ):

        if self.contract is None:

            raise RuntimeError(
                "Contract is not deployed."
            )


        if isinstance(transaction_id, bytes):

            transaction_id_bytes = transaction_id

        else:

            transaction_id_bytes = bytes(
                transaction_id
            )


        return (
            self.contract
            .functions
            .processedTransactions(
                transaction_id_bytes
            )
            .call()
        )


# ============================================================
# DIRECT TEST
# ============================================================

if __name__ == "__main__":

    print()
    print("=" * 70)
    print("EVM CLIENT TEST")
    print("=" * 70)

    try:

        client = EVMClient()

        print()
        print("Connected successfully.")

        print(
            f"Account : {client.account}"
        )

        print(
            f"Chain ID: {client.w3.eth.chain_id}"
        )

        result = client.deploy_contract()

        print()
        print("Deployment successful.")

        print(
            f"Contract Address : "
            f"{result['contract_address']}"
        )

        print(
            f"Transaction Hash : "
            f"{result['tx_hash']}"
        )

        print(
            f"Block Number     : "
            f"{result['block_number']}"
        )

        print(
            f"Gas Used         : "
            f"{result['gas_used']}"
        )

        print(
            f"Deployment Time  : "
            f"{result['deployment_time_ms']:.3f} ms"
        )

    except Exception as e:

        print()
        print("ERROR:")
        print(str(e))
