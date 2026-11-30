import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/block_metrics.csv")

plt.plot(df["block_index"], df["block_size"])

plt.xlabel("Block Index")
plt.ylabel("Block Size (bytes)")

plt.title("Hybrid Blockchain Block Growth")

plt.show()
