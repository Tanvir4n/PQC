"""
Final Digital Signature Performance Comparison

Reads:
results/csv/
    ecdsa_keygen.csv
    ecdsa_sign.csv
    ecdsa_verify.csv
    ecdsa_size.csv

    dilithium_keygen.csv
    dilithium_sign.csv
    dilithium_verify.csv
    dilithium_size.csv

    hybrid_keygen.csv
    hybrid_sign.csv
    hybrid_verify.csv
    hybrid_size.csv
"""

import pandas as pd

# =====================================================
# Helper Functions
# =====================================================

def mean_from_csv(file):

    df = pd.read_csv(file)

    return round(df.iloc[:,1].mean(),4)


def size_from_csv(file):

    df = pd.read_csv(file)

    return (
        int(df.iloc[0,1]),
        int(df.iloc[0,2]),
        int(df.iloc[0,3])
    )

# =====================================================
# ECDSA
# =====================================================

ecdsa_key = mean_from_csv(
    "results/csv/ecdsa_keygen.csv"
)

ecdsa_sign = mean_from_csv(
    "results/csv/ecdsa_sign.csv"
)

ecdsa_verify = mean_from_csv(
    "results/csv/ecdsa_verify.csv"
)

ecdsa_sig, ecdsa_pub, ecdsa_pri = size_from_csv(
    "results/csv/ecdsa_size.csv"
)

# =====================================================
# Dilithium
# =====================================================

dil_key = mean_from_csv(
    "results/csv/dilithium_keygen.csv"
)

dil_sign = mean_from_csv(
    "results/csv/dilithium_sign.csv"
)

dil_verify = mean_from_csv(
    "results/csv/dilithium_verify.csv"
)

dil_sig, dil_pub, dil_pri = size_from_csv(
    "results/csv/dilithium_size.csv"
)

# =====================================================
# Hybrid
# =====================================================

hy_key = mean_from_csv(
    "results/csv/hybrid_keygen.csv"
)

hy_sign = mean_from_csv(
    "results/csv/hybrid_sign.csv"
)

hy_verify = mean_from_csv(
    "results/csv/hybrid_verify.csv"
)

hy_sig, hy_pub, hy_pri = size_from_csv(
    "results/csv/hybrid_size.csv"
)

# =====================================================
# Final Table
# =====================================================

table = pd.DataFrame({

    "Method":[
        "ECDSA",
        "ML-DSA-65",
        "Proposed Hybrid (ECDSA + ML-DSA-65)"
    ],

    "Key Generation (ms)":[
        ecdsa_key,
        dil_key,
        hy_key
    ],

    "Signing (ms)":[
        ecdsa_sign,
        dil_sign,
        hy_sign
    ],

    "Verification (ms)":[
        ecdsa_verify,
        dil_verify,
        hy_verify
    ],

    "Signature Size (Bytes)":[
        ecdsa_sig,
        dil_sig,
        hy_sig
    ],

    "Public Key (Bytes)":[
        ecdsa_pub,
        dil_pub,
        hy_pub
    ],

    "Private Key (Bytes)":[
        ecdsa_pri,
        dil_pri,
        hy_pri
    ]

})

print()
print("="*120)
print("DIGITAL SIGNATURE PERFORMANCE COMPARISON")
print("="*120)
print(table)
print("="*120)

table.to_csv(
    "results/csv/final_comparison.csv",
    index=False
)

print()
print("Saved -> results/csv/final_comparison.csv")
