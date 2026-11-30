"""
summary_ecdsa.py
-----------------------------------------
Generate Final ECDSA Summary

Reads

ecdsa_keygen.csv
ecdsa_sign.csv
ecdsa_verify.csv
ecdsa_size.csv

Outputs

ecdsa_summary.csv
"""

import os

import pandas as pd

CSV_DIR = "results/csv"

keygen = pd.read_csv(
    os.path.join(CSV_DIR, "ecdsa_keygen.csv")
)

sign = pd.read_csv(
    os.path.join(CSV_DIR, "ecdsa_sign.csv")
)

verify = pd.read_csv(
    os.path.join(CSV_DIR, "ecdsa_verify.csv")
)

size = pd.read_csv(
    os.path.join(CSV_DIR, "ecdsa_size.csv")
)

summary = pd.DataFrame({

    "Method":["ECDSA"],

    "KeyGen(ms)":[
        keygen["KeyGen_ms"].mean()
    ],

    "Sign(ms)":[
        sign["Sign_ms"].mean()
    ],

    "Verify(ms)":[
        verify["Verify_ms"].mean()
    ],

    "Signature Size(Bytes)":[
        size["Signature_Size_Bytes"][0]
    ],

    "Public Key(Bytes)":[
        size["Public_Key_Size_Bytes"][0]
    ],

    "Private Key(Bytes)":[
        size["Private_Key_Size_Bytes"][0]
    ]

})

summary.to_csv(

    os.path.join(

        CSV_DIR,

        "ecdsa_summary.csv"

    ),

    index=False

)

print()

print(summary)

print()

print("Saved : results/csv/ecdsa_summary.csv")
