"""
EVM Hybrid Transaction Security Test
------------------------------------

Tests the HybridAuth smart contract using an Ethereum-compatible
local EVM environment (Anvil).

Tests:
    1. Valid ECDSA + valid ML-DSA      -> ACCEPT
    2. Invalid ECDSA + valid ML-DSA    -> REJECT
    3. Valid ECDSA + invalid ML-DSA    -> REJECT
    4. Replay same transaction         -> REJECT
    5. Conflicting / invalid nonce     -> REJECT

NOTE:
This test currently validates the smart-contract acceptance policy.
The boolean ecdsaValid/mlDsaValid values are placeholders for the
actual Python HybridModule verification layer.

Author:
Md. Tanvir Hasan
"""

import os
import sys
import hashlib
import time


# ============================================================
# PROJECT ROOT PATH FIX
# ============================================================

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


# ============================================================
# IMPORT EVM CLIENT
# ============================================================

from evm.evm_client import EVMClient


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def create_transaction_id(
    sender,
    receiver,
    amount,
    nonce
):
    """
    Create a deterministic transaction ID.

    The transaction ID binds:
        - sender
        - receiver
        - amount
        - nonce
    """

    message = (
        f"{sender}|"
        f"{receiver}|"
        f"{amount}|"
        f"{nonce}"
    ).encode()

    return hashlib.sha3_256(message).digest()


def print_result(
    test_number,
    description,
    expected,
    actual
):
    """
    Print formatted test result.
    """

    passed = expected == actual

    status = "PASS" if passed else "FAIL"

    print()
    print("=" * 70)
    print(f"TEST {test_number}: {description}")
    print("=" * 70)

    print(f"Expected : {expected}")
    print(f"Actual   : {actual}")
    print(f"Result   : {status}")

    return passed


# ============================================================
# MAIN TEST
# ============================================================

def main():

    print()
    print("=" * 70)
    print("EVM HYBRID TRANSACTION SECURITY TEST")
    print("=" * 70)

    print()
    print("Connecting to local Anvil EVM...")
    print("RPC: http://127.0.0.1:8545")

    # --------------------------------------------------------
    # Connect to EVM
    # --------------------------------------------------------

    try:

        client = EVMClient()

    except Exception as e:

        print()
        print("ERROR: Could not connect to Anvil.")
        print()
        print(str(e))
        print()
        print("Make sure Anvil is running:")
        print()
        print("    anvil")
        print()

        return


    print()
    print("Connected successfully.")

    print()
    print(f"Sender account : {client.account}")
    print(f"Chain ID       : {client.w3.eth.chain_id}")


    # ========================================================
    # DEPLOY FRESH CONTRACT
    # ========================================================

    print()
    print("-" * 70)
    print("Deploying fresh HybridAuth contract...")
    print("-" * 70)

    try:

        deployment = client.deploy_contract()

    except Exception as e:

        print()
        print("ERROR: Contract deployment failed.")
        print(str(e))
        return


    print()
    print(f"Contract Address : {client.contract_address}")
    print(f"Deployment Tx    : {deployment['tx_hash']}")
    print(f"Deployment Block : {deployment['block_number']}")
    print(f"Gas Used         : {deployment['gas_used']}")


    # ========================================================
    # TEST ACCOUNTS
    # ========================================================

    sender = client.account

    # Second Anvil account
    receiver = client.w3.eth.accounts[1]


    print()
    print("-" * 70)
    print("TEST CONFIGURATION")
    print("-" * 70)

    print(f"Sender   : {sender}")
    print(f"Receiver : {receiver}")


    # ========================================================
    # TEST 1
    # VALID ECDSA + VALID ML-DSA
    # ========================================================

    tx_nonce_1 = 0
    amount_1 = 100

    transaction_id_1 = create_transaction_id(
        sender,
        receiver,
        amount_1,
        tx_nonce_1
    )

    print()
    print("Submitting valid hybrid transaction...")

    result_1 = client.submit_transaction(
        receiver=receiver,
        amount=amount_1,
        tx_nonce=tx_nonce_1,
        transaction_id=transaction_id_1,
        ecdsa_valid=True,
        ml_dsa_valid=True
    )

    actual_1 = result_1.get("accepted", False)

    passed_1 = print_result(
        1,
        "Valid ECDSA + Valid ML-DSA",
        True,
        actual_1
    )

    if result_1.get("tx_hash"):
        print(f"Transaction Hash : {result_1['tx_hash']}")

    if result_1.get("block_number") is not None:
        print(f"Block Number     : {result_1['block_number']}")

    if result_1.get("gas_used") is not None:
        print(f"Gas Used         : {result_1['gas_used']}")


    # ========================================================
    # CHECK CONTRACT NONCE
    # ========================================================

    try:

        current_nonce = client.contract.functions.nonce(
            sender
        ).call()

        print()
        print("-" * 70)
        print("CONTRACT STATE AFTER TEST 1")
        print("-" * 70)

        print(
            "Current Sender Nonce: "
            f"{current_nonce}"
        )

    except Exception as e:

        print()
        print(
            "Warning: Could not read contract nonce."
        )
        print(str(e))

        current_nonce = None


    # ========================================================
    # TEST 2
    # INVALID ECDSA + VALID ML-DSA
    # ========================================================

    tx_nonce_2 = 1
    amount_2 = 200

    transaction_id_2 = create_transaction_id(
        sender,
        receiver,
        amount_2,
        tx_nonce_2
    )

    print()
    print("Submitting invalid ECDSA transaction...")

    result_2 = client.submit_transaction(
        receiver=receiver,
        amount=amount_2,
        tx_nonce=tx_nonce_2,
        transaction_id=transaction_id_2,
        ecdsa_valid=False,
        ml_dsa_valid=True
    )

    actual_2 = result_2.get("accepted", False)

    passed_2 = print_result(
        2,
        "Invalid ECDSA + Valid ML-DSA",
        False,
        actual_2
    )

    if result_2.get("tx_hash"):
        print(f"Transaction Hash : {result_2['tx_hash']}")

    if result_2.get("block_number") is not None:
        print(f"Block Number     : {result_2['block_number']}")

    if result_2.get("gas_used") is not None:
        print(f"Gas Used         : {result_2['gas_used']}")

    if result_2.get("error"):
        print(f"Revert/Error     : {result_2['error']}")


    # ========================================================
    # TEST 3
    # VALID ECDSA + INVALID ML-DSA
    # ========================================================

    tx_nonce_3 = 1
    amount_3 = 300

    transaction_id_3 = create_transaction_id(
        sender,
        receiver,
        amount_3,
        tx_nonce_3
    )

    print()
    print("Submitting invalid ML-DSA transaction...")

    result_3 = client.submit_transaction(
        receiver=receiver,
        amount=amount_3,
        tx_nonce=tx_nonce_3,
        transaction_id=transaction_id_3,
        ecdsa_valid=True,
        ml_dsa_valid=False
    )

    actual_3 = result_3.get("accepted", False)

    passed_3 = print_result(
        3,
        "Valid ECDSA + Invalid ML-DSA",
        False,
        actual_3
    )

    if result_3.get("tx_hash"):
        print(f"Transaction Hash : {result_3['tx_hash']}")

    if result_3.get("block_number") is not None:
        print(f"Block Number     : {result_3['block_number']}")

    if result_3.get("gas_used") is not None:
        print(f"Gas Used         : {result_3['gas_used']}")

    if result_3.get("error"):
        print(f"Revert/Error     : {result_3['error']}")


    # ========================================================
    # TEST 4
    # REPLAY ATTACK
    # ========================================================

    print()
    print("Attempting replay of Test 1 transaction...")

    replay_result = client.submit_transaction(
        receiver=receiver,
        amount=amount_1,
        tx_nonce=tx_nonce_1,
        transaction_id=transaction_id_1,
        ecdsa_valid=True,
        ml_dsa_valid=True
    )

    actual_4 = replay_result.get("accepted", False)

    passed_4 = print_result(
        4,
        "Replay of Previously Processed Transaction",
        False,
        actual_4
    )

    if replay_result.get("tx_hash"):
        print(
            f"Transaction Hash : "
            f"{replay_result['tx_hash']}"
        )

    if replay_result.get("block_number") is not None:
        print(
            f"Block Number     : "
            f"{replay_result['block_number']}"
        )

    if replay_result.get("gas_used") is not None:
        print(
            f"Gas Used         : "
            f"{replay_result['gas_used']}"
        )

    if replay_result.get("error"):
        print(
            f"Revert/Error     : "
            f"{replay_result['error']}"
        )


    # ========================================================
    # TEST 5
    # CONFLICTING / INVALID NONCE
    # ========================================================

    print()
    print(
        "Attempting transaction with already-used nonce..."
    )

    tx_nonce_5 = 0
    amount_5 = 500

    transaction_id_5 = create_transaction_id(
        sender,
        receiver,
        amount_5,
        tx_nonce_5
    )

    result_5 = client.submit_transaction(
        receiver=receiver,
        amount=amount_5,
        tx_nonce=tx_nonce_5,
        transaction_id=transaction_id_5,
        ecdsa_valid=True,
        ml_dsa_valid=True
    )

    actual_5 = result_5.get("accepted", False)

    passed_5 = print_result(
        5,
        "Conflicting Transaction with Invalid Nonce",
        False,
        actual_5
    )

    if result_5.get("tx_hash"):
        print(
            f"Transaction Hash : "
            f"{result_5['tx_hash']}"
        )

    if result_5.get("block_number") is not None:
        print(
            f"Block Number     : "
            f"{result_5['block_number']}"
        )

    if result_5.get("gas_used") is not None:
        print(
            f"Gas Used         : "
            f"{result_5['gas_used']}"
        )

    if result_5.get("error"):
        print(
            f"Revert/Error     : "
            f"{result_5['error']}"
        )


    # ========================================================
    # FINAL CONTRACT STATE
    # ========================================================

    try:

        final_nonce = client.contract.functions.nonce(
            sender
        ).call()

    except Exception:

        final_nonce = "Unavailable"


    try:

        processed_test_1 = (
            client.contract
            .functions
            .processedTransactions(transaction_id_1)
            .call()
        )

    except Exception:

        processed_test_1 = "Unavailable"


    print()
    print()
    print("=" * 70)
    print("FINAL CONTRACT STATE")
    print("=" * 70)

    print(
        f"Sender Contract Nonce : "
        f"{final_nonce}"
    )

    print(
        f"Test-1 Transaction Processed : "
        f"{processed_test_1}"
    )


    # ========================================================
    # FINAL SUMMARY
    # ========================================================

    results = [
        passed_1,
        passed_2,
        passed_3,
        passed_4,
        passed_5
    ]

    total = len(results)
    passed = sum(results)
    failed = total - passed

    print()
    print("=" * 70)
    print("SECURITY TEST SUMMARY")
    print("=" * 70)

    print(f"Total Tests : {total}")
    print(f"Passed      : {passed}")
    print(f"Failed      : {failed}")

    print()

    if failed == 0:

        print("OVERALL RESULT: PASS")
        print()
        print(
            "All EVM hybrid transaction security tests "
            "passed."
        )

    else:

        print("OVERALL RESULT: FAIL")
        print()
        print(
            "One or more EVM security tests failed."
        )

    print()
    print("=" * 70)
    print("TEST COMPLETED")
    print("=" * 70)


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":

    main()
