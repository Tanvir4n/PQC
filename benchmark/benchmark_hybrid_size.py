import os
import sys
import pandas as pd

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)
sys.path.insert(0, PROJECT_ROOT)

from crypto.hybrid_module import HybridModule

h = HybridModule()

message = b"Hybrid Blockchain"

signature = h.sign(message)

df = pd.DataFrame({

    "Method":["Proposed Hybrid"],

    "Signature_Size_Bytes":[
        h.signature_size(signature)
    ],

    "Public_Key_Size_Bytes":[
        h.public_key_size()
    ],

    "Private_Key_Size_Bytes":[
        h.private_key_size()
    ]

})

df.to_csv(
    "results/csv/hybrid_size.csv",
    index=False
)

print(df)
