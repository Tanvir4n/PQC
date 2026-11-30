import os

import pandas as pd
import matplotlib.pyplot as plt


PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

CSV_FILE = os.path.join(
    PROJECT_ROOT,
    "results",
    "hybrid_cpu_benchmark.csv"
)

OUTPUT_DIR = os.path.join(
    PROJECT_ROOT,
    "results"
)


df = pd.read_csv(CSV_FILE)


# ---------------------------------------------------------
# Print publication table
# ---------------------------------------------------------

print("\nPublication Table\n")

print(
    df[
        [
            "transactions",
            "cpu_mean_percent",
            "cpu_std_percent",
            "tps_mean",
            "tps_std",
            "latency_ms_mean"
        ]
    ].to_string(
        index=False
    )
)


# ---------------------------------------------------------
# CPU utilization plot
# ---------------------------------------------------------

plt.figure(
    figsize=(8, 5)
)

plt.errorbar(
    df["transactions"],
    df["cpu_mean_percent"],
    yerr=df["cpu_std_percent"],
    marker="o",
    capsize=4
)

plt.xlabel(
    "Number of Transactions"
)

plt.ylabel(
    "Mean CPU Utilization (%)"
)

plt.title(
    "CPU Utilization of Hybrid ECDSA + ML-DSA Processing"
)

plt.grid(
    True,
    alpha=0.3
)

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "cpu_utilization.png"
    ),
    dpi=300
)

plt.close()


# ---------------------------------------------------------
# TPS plot
# ---------------------------------------------------------

plt.figure(
    figsize=(8, 5)
)

plt.errorbar(
    df["transactions"],
    df["tps_mean"],
    yerr=df["tps_std"],
    marker="o",
    capsize=4
)

plt.xlabel(
    "Number of Transactions"
)

plt.ylabel(
    "Throughput (TPS)"
)

plt.title(
    "Hybrid Transaction Throughput"
)

plt.grid(
    True,
    alpha=0.3
)

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "hybrid_tps.png"
    ),
    dpi=300
)

plt.close()


# ---------------------------------------------------------
# Latency plot
# ---------------------------------------------------------

plt.figure(
    figsize=(8, 5)
)

plt.plot(
    df["transactions"],
    df["latency_ms_mean"],
    marker="o"
)

plt.xlabel(
    "Number of Transactions"
)

plt.ylabel(
    "Average Latency (ms/transaction)"
)

plt.title(
    "Hybrid Transaction Latency"
)

plt.grid(
    True,
    alpha=0.3
)

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_DIR,
        "hybrid_latency.png"
    ),
    dpi=300
)

plt.close()


print(
    "\nFigures saved in:"
)

print(
    OUTPUT_DIR
)
