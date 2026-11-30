"""
Protocol-Level Security Ablation Experiment
--------------------------------------------

Evaluates the incremental security contribution of:

    1. Key Binding
    2. Domain Separation
    3. Versioning
    4. AND Verification
    5. Replay Protection

The experiment maps each protocol mechanism to a
corresponding attack class.

Output:
    results/security/protocol_ablation.csv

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
        "..",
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


# ============================================================
# Protocol Ablation Engine
# ============================================================

from security.ablation.protocol_engine import (

    ABLATION_CONFIGS,

    ProtocolEngine,

    test_key_misbinding,

    test_cross_domain_reuse,

    test_version_downgrade,

    test_partial_signature_attack,

    test_replay_attack,

    test_forgery,
)


# ============================================================
# Experiment Configuration
# ============================================================

NUM_TRIALS = 100

OUTPUT_DIR = (
    "results/security"
)

OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "protocol_ablation.csv"
)


# ============================================================
# Percentage Function
# ============================================================

def calculate_percentage(
    results
):

    if len(results) == 0:

        return 0.0

    blocked = sum(
        1
        for result in results
        if result
    )

    return (
        blocked
        /
        len(results)
    ) * 100.0


# ============================================================
# Main Ablation Experiment
# ============================================================

def run_ablation():

    os.makedirs(
        OUTPUT_DIR,
        exist_ok=True
    )

    rows = []

    print()
    print("=" * 78)
    print("PROTOCOL-LEVEL SECURITY ABLATION")
    print("=" * 78)

    print(
        f"Number of trials per attack/configuration: "
        f"{NUM_TRIALS}"
    )

    print("=" * 78)

    # ========================================================
    # Configuration Loop
    # ========================================================

    for config in ABLATION_CONFIGS:

        print()
        print("-" * 78)
        print(
            f"Configuration: {config.name}"
        )
        print("-" * 78)

        # ----------------------------------------------------
        # Result containers
        # ----------------------------------------------------

        key_binding_results = []

        domain_results = []

        version_results = []

        partial_results = []

        replay_results = []

        forgery_results = []

        # ====================================================
        # Repeated Trials
        # ====================================================

        for _ in range(NUM_TRIALS):

            # ------------------------------------------------
            # Key-Misbinding Attack
            # ------------------------------------------------

            engine = ProtocolEngine(
                config
            )

            key_binding_results.append(
                test_key_misbinding(
                    engine
                )
            )

            # ------------------------------------------------
            # Cross-Domain Attack
            # ------------------------------------------------

            engine = ProtocolEngine(
                config
            )

            domain_results.append(
                test_cross_domain_reuse(
                    engine
                )
            )

            # ------------------------------------------------
            # Version Downgrade Attack
            # ------------------------------------------------

            engine = ProtocolEngine(
                config
            )

            version_results.append(
                test_version_downgrade(
                    engine
                )
            )

            # ------------------------------------------------
            # Partial-Signature Attack
            # ------------------------------------------------

            engine = ProtocolEngine(
                config
            )

            partial_results.append(
                test_partial_signature_attack(
                    engine
                )
            )

            # ------------------------------------------------
            # Replay Attack
            # ------------------------------------------------

            engine = ProtocolEngine(
                config
            )

            replay_results.append(
                test_replay_attack(
                    engine
                )
            )

            # ------------------------------------------------
            # Generic Forgery
            # ------------------------------------------------

            engine = ProtocolEngine(
                config
            )

            forgery_results.append(
                test_forgery(
                    engine
                )

            )

        # ====================================================
        # Calculate Attack Prevention Rates
        # ====================================================

        key_binding_blocked = calculate_percentage(
            key_binding_results
        )

        domain_blocked = calculate_percentage(
            domain_results
        )

        version_blocked = calculate_percentage(
            version_results
        )

        partial_blocked = calculate_percentage(
            partial_results
        )

        replay_blocked = calculate_percentage(
            replay_results
        )

        forgery_blocked = calculate_percentage(
            forgery_results
        )

        # ====================================================
        # Print Results
        # ====================================================

        print(
            f"Key-Misbinding Blocked      : "
            f"{key_binding_blocked:.2f}%"
        )

        print(
            f"Cross-Domain Blocked        : "
            f"{domain_blocked:.2f}%"
        )

        print(
            f"Downgrade Blocked           : "
            f"{version_blocked:.2f}%"
        )

        print(
            f"Partial-Signature Blocked   : "
            f"{partial_blocked:.2f}%"
        )

        print(
            f"Replay Blocked              : "
            f"{replay_blocked:.2f}%"
        )

        print(
            f"Forgery Blocked             : "
            f"{forgery_blocked:.2f}%"
        )

        # ====================================================
        # Store Row
        # ====================================================

        rows.append({

            "Configuration":
                config.name,

            "Key Binding":
                "Yes"
                if config.key_binding
                else "No",

            "Domain Separation":
                "Yes"
                if config.domain_separation
                else "No",

            "Versioning":
                "Yes"
                if config.versioning
                else "No",

            "AND Verification":
                "Yes"
                if config.and_verification
                else "No",

            "Replay Protection":
                "Yes"
                if config.replay_protection
                else "No",

            "Key-Misbinding Blocked (%)":
                round(
                    key_binding_blocked,
                    2
                ),

            "Cross-Domain Blocked (%)":
                round(
                    domain_blocked,
                    2
                ),

            "Downgrade Blocked (%)":
                round(
                    version_blocked,
                    2
                ),

            "Partial-Signature Blocked (%)":
                round(
                    partial_blocked,
                    2
                ),

            "Replay Blocked (%)":
                round(
                    replay_blocked,
                    2
                ),

            "Forgery Blocked (%)":
                round(
                    forgery_blocked,
                    2
                ),
        })

    # ========================================================
    # CSV Columns
    # ========================================================

    fieldnames = [

        "Configuration",

        "Key Binding",

        "Domain Separation",

        "Versioning",

        "AND Verification",

        "Replay Protection",

        "Key-Misbinding Blocked (%)",

        "Cross-Domain Blocked (%)",

        "Downgrade Blocked (%)",

        "Partial-Signature Blocked (%)",

        "Replay Blocked (%)",

        "Forgery Blocked (%)",
    ]

    # ========================================================
    # Write CSV
    # ========================================================

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        writer.writerows(
            rows
        )

    # ========================================================
    # Final Message
    # ========================================================

    print()
    print("=" * 78)
    print("ABLATION EXPERIMENT COMPLETED")
    print("=" * 78)

    print(
        f"Results saved to:"
    )

    print(
        OUTPUT_FILE
    )

    print("=" * 78)
    print()


# ============================================================
# Entry Point
# ============================================================

if __name__ == "__main__":

    run_ablation()
