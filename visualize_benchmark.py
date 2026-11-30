import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv("results/performance.csv")

metrics = df["metric"]
values = df["value"]

# Create figure
plt.figure(figsize=(9,5))

# Create bars
bars = plt.bar(metrics, values)

# Add value labels on top of bars
for bar, value in zip(bars, values):

    # Different formatting for small float values
    if value < 1:
        label = f"{value:.4f}"
    else:
        label = f"{value:.0f}"

    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        label,
        ha='center',
        va='bottom',
        fontsize=10,
        fontweight='bold'
    )

# Titles and labels
plt.title("Hybrid Cryptography Performance Benchmark")
plt.xlabel("Metric")
plt.ylabel("Value")

# Add small margin on top
plt.ylim(0, max(values) * 1.1)

# Layout
plt.tight_layout()

# Save graph
plt.savefig("results/benchmark_plot.png")

print("Graph saved in results folder")
