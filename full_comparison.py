import matplotlib.pyplot as plt
import numpy as np

# =====================================================
# DATA
# =====================================================

schemes = ['ECDSA', 'Dilithium2', 'Hybrid']

sign_times = [0.0008, 0.0021, 0.0029]
verify_times = [0.0012, 0.0038, 0.0049]
sig_sizes = [64, 2420, 2484]

x = np.arange(len(schemes))
width = 0.25

# =====================================================
# SIGN + VERIFY TIME COMPARISON
# =====================================================

plt.figure(figsize=(9,5))

bars1 = plt.bar(x - width/2, sign_times, width, label='Sign Time')
bars2 = plt.bar(x + width/2, verify_times, width, label='Verify Time')

# Add value labels
for bars in [bars1, bars2]:
    for bar in bars:
        plt.text(
            bar.get_x() + bar.get_width()/2,
            bar.get_height(),
            f"{bar.get_height():.4f}",
            ha='center',
            va='bottom',
            fontsize=9
        )

plt.xticks(x, schemes)

plt.ylabel("Time (seconds)")
plt.title("Signing and Verification Time Comparison")
plt.legend()

plt.tight_layout()

plt.savefig("time_comparison.png")

plt.show()

# =====================================================
# SIGNATURE SIZE COMPARISON
# =====================================================

plt.figure(figsize=(9,5))

bars = plt.bar(schemes, sig_sizes)

# Add value labels
for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        f"{int(bar.get_height())} B",
        ha='center',
        va='bottom',
        fontsize=9
    )

plt.ylabel("Signature Size (Bytes)")
plt.title("Signature Size Comparison")

plt.tight_layout()

plt.savefig("signature_size_comparison.png")

plt.show()
