import pandas as pd

key = pd.read_csv("results/csv/hybrid_keygen.csv")
sign = pd.read_csv("results/csv/hybrid_sign.csv")
verify = pd.read_csv("results/csv/hybrid_verify.csv")
size = pd.read_csv("results/csv/hybrid_size.csv")

summary = pd.DataFrame({

    "Method":["Proposed Hybrid"],

    "KeyGen(ms)":[key["KeyGen_ms"].mean()],

    "Sign(ms)":[sign["Sign_ms"].mean()],

    "Verify(ms)":[verify["Verify_ms"].mean()],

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
    "results/csv/hybrid_summary.csv",
    index=False
)

print(summary)
