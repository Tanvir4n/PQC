import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/full_comparison.csv")

metrics = df["metric"]
classical = df["classical"]
hybrid = df["hybrid"]

x = range(len(metrics))

plt.figure(figsize=(8,5))

plt.bar(x, classical, width=0.4, label="Classical")
plt.bar([i + 0.4 for i in x], hybrid, width=0.4, label="Hybrid")

plt.xticks([i + 0.2 for i in x], metrics)

plt.title("Classical vs Hybrid Signature Performance")
plt.ylabel("Time (seconds)")

plt.legend()

plt.savefig("results/full_comparison_graph.png")

plt.close()
