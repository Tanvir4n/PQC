import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv("results/comparison.csv")

# Create figure
plt.figure(figsize=(7,5))

# Bar plot
plt.bar(df["type"], df["time"])

# Title and labels
plt.title("Classical vs Hybrid Signing Time", fontsize=14)
plt.ylabel("Time (seconds)", fontsize=12)

# IMPORTANT FIX → prevent ylabel cutting
plt.tight_layout()

# Save figure
plt.savefig("results/signing_comparison.png", dpi=300, bbox_inches='tight')

# Show
plt.show()
