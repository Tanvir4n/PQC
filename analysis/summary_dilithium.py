import os
import pandas as pd

CSV_DIR = "results/csv"

keygen = pd.read_csv(os.path.join(CSV_DIR, "dilithium_keygen.csv"))
sign = pd.read_csv(os.path.join(CSV_DIR, "dilithium_sign.csv"))
verify = pd.read_csv(os.path.join(CSV_DIR, "dilithium_verify.csv"))
size = pd.read_csv(os.path.join(CSV_DIR, "dilithium_size.csv"))

summary = pd.DataFrame({

    "Method": ["ML-DSA-65"],

    "KeyGen(ms)": [
        keygen["KeyGen_ms"].mean()
    ],

    "Sign(ms)": [
        sign["Sign_ms"].mean()
    ],

    "Verify(ms)": [
        verify["Verify_ms"].mean()
    ],

    "Signature Size(Bytes)": [
        size["Signature_Size_Bytes"][0]
    ],

    "Public Key(Bytes)": [
        size["Public_Key_Size_Bytes"][0]
    ],

    "Private Key(Bytes)": [
        size["Private_Key_Size_Bytes"][0]
    ]

})

summary.to_csv(
    os.path.join(CSV_DIR, "dilithium_summary.csv"),
    index=False
)

print(summary)
