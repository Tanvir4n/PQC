<p align="center">
  <img src="assets/hero.svg" alt="Hybrid PQC: ECDSA + ML-DSA-65 Framework" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Post--Quantum-ML--DSA--65%20%2F%20ML--DSA--44-8B5CF6?style=for-the-badge" alt="ML-DSA">
  <img src="https://img.shields.io/badge/Classical-ECDSA%20(SECP256k1)-06B6D4?style=for-the-badge" alt="ECDSA">
  <img src="https://img.shields.io/badge/Python-3.10%20%7C%203.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Solidity-0.8.28%20(EVM)-363636?style=for-the-badge&logo=solidity&logoColor=white" alt="Solidity">
  <img src="https://img.shields.io/badge/Powered%20by-liboqs-10B981?style=for-the-badge" alt="liboqs">
</p>

# Hybrid PQC: Quantum-Resistant Blockchain Authentication Framework

A research and engineering framework implementing a **Hybrid Digital Signature Architecture** that combines classical **ECDSA (`SECP256k1`)** with NIST-standardized post-quantum **ML-DSA-65 / ML-DSA-44 (CRYSTALS-Dilithium)** via `liboqs`.

The repository covers the full stack: cryptographic primitives, a custom blockchain & P2P network simulator, phased classical-to-PQC migration modeling, an Ethereum-compatible `HybridAuth` smart contract, adversarial security ablation tests, and performance/scalability evaluation.

---

## Key Features

- **Dual-Signature Hybrid Cryptography (`crypto/`, `hybrid_crypto.py`)**
  - Canonical **SHA3-512** message digesting (`crypto/hybrid_module.py`).
  - Strict **AND** verification policy: a transaction is valid only when both the classical ECDSA signature and the post-quantum ML-DSA signature verify.
  - Hybrid address derivation via SHA-256 over concatenated classical and post-quantum public keys.
- **Blockchain & Network Simulation (`blockchain/`, `network/`)**
  - Block, transaction, and chain state management with ECDSA, Dilithium, and Hybrid signature support.
  - Discrete-event network simulation (`simpy`) for block propagation, latency, and throughput (TPS).
- **Phased Migration Engine (`migration/`)**
  - Simulates transitioning a live network across **Classical**, **Hybrid**, and **Pure PQC** phases with compatibility checks and controller orchestration.
- **EVM Smart Contract Layer (`evm/`)**
  - `HybridAuth.sol` (Solidity `^0.8.28`) enforcing sender nonce validation, replay protection (`processedTransactions`), transaction uniqueness, and hybrid `ecdsaValid && mlDsaValid` acceptance policy.
- **Security Attack & Ablation Suite (`security/`)**
  - Adversarial tests for **replay**, **forgery**, **double-spending**, and **MITM** attacks.
  - Protocol ablation engine (`security/ablation/run_ablation.py`) evaluating key binding, domain separation, versioning, AND verification, and replay protection.
- **Benchmarking & Scalability Evaluation (`benchmark/`, `Performance_and_Scalability_Evaluation/`, `analysis/`)**
  - Micro-benchmarks for key generation, signing, verification, key/signature sizes, and CPU usage.
  - Scalability projections for node count, propagation delay, storage growth, and real TPS/latency under load.

---

## Architecture

```mermaid
flowchart LR
    M["Transaction Payload"] --> H["SHA3-512 Canonical Digest"]
    H --> E["ECDSA (SECP256k1) Sign"]
    H --> P["ML-DSA-65 (Dilithium) Sign"]
    E --> V{"Hybrid AND Policy<br/>Key Binding · Domain · Nonce"}
    P --> V
    V -->|"ecdsaValid && mlDsaValid"| B["Blockchain / EVM HybridAuth.sol"]
```

---

## Benchmark & Security Results

### Cryptographic Performance Comparison

Measured results from [`results/csv/final_comparison.csv`](results/csv/final_comparison.csv):

| Method | KeyGen (ms) | Sign (ms) | Verify (ms) | Signature Size (B) | Public Key (B) | Private Key (B) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **ECDSA** | 0.4398 | 0.4774 | 0.3985 | 70 | 65 | 135 |
| **ML-DSA-65** | 0.0550 | 0.1374 | 0.0624 | 3,309 | 1,952 | 4,032 |
| **Proposed Hybrid (ECDSA + ML-DSA-65)** | 0.5488 | 0.6434 | 0.5248 | 3,379 | 2,017 | 4,167 |

<p align="center">
  <img src="results/full_comparison_graph.png" alt="Full Cryptographic Comparison" width="85%">
</p>

### Protocol Security Ablation

Measured results from [`results/security/protocol_ablation.csv`](results/security/protocol_ablation.csv):

| Configuration | Key Binding | Domain Sep. | Versioning | AND Verify | Replay Prot. | Key-Misbinding Blocked | Partial-Sig Blocked | Replay Blocked | Forgery Blocked |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline** | No | No | No | No | No | 0.0% | 0.0% | 0.0% | 100.0% |
| **+ Key Binding** | Yes | No | No | No | No | 100.0% | 0.0% | 0.0% | 100.0% |
| **+ Domain Separation** | Yes | Yes | No | No | No | 100.0% | 0.0% | 0.0% | 100.0% |
| **+ Versioning** | Yes | Yes | Yes | No | No | 100.0% | 0.0% | 0.0% | 100.0% |
| **+ AND Verification** | Yes | Yes | Yes | Yes | No | 100.0% | 100.0% | 0.0% | 100.0% |
| **Full Framework** | **Yes** | **Yes** | **Yes** | **Yes** | **Yes** | **100.0%** | **100.0%** | **100.0%** | **100.0%** |

---

## Repository Structure

```text
hybrid_pqc/
├── assets/
│   └── hero.svg                         # Project SVG hero banner
├── crypto/
│   ├── ecdsa_module.py                  # Classical ECDSA (SECP256k1) wrapper
│   ├── dilithium_module.py              # Post-Quantum ML-DSA-65 (liboqs) wrapper
│   └── hybrid_module.py                 # Hybrid SHA3-512 + ECDSA + ML-DSA-65 engine
├── blockchain/
│   ├── block.py                         # Block data structure & hashing
│   ├── transaction.py                   # Transaction model
│   └── blockchain.py                    # Chain state & validation
├── evm/
│   ├── contracts/HybridAuth.sol         # Solidity 0.8.28 stateful hybrid auth contract
│   ├── compile_contract.py              # Solc compiler script (py-solc-x)
│   ├── deploy.py                        # Web3 deployment script
│   ├── evm_client.py                    # Python-EVM client interface
│   └── test_hybrid_transaction.py       # End-to-end EVM hybrid transaction test
├── migration/
│   ├── classical/                       # Classical-only nodes & network
│   ├── hybrid/                          # Hybrid nodes & network
│   ├── pqc/                             # Pure PQC nodes & network
│   ├── controller/                      # Migration controller & phases
│   ├── engine/                          # Compatibility engine
│   └── migration_simulation.py          # Full phased migration simulation
├── security/
│   ├── ablation/                        # Protocol ablation engine & runner
│   ├── replay_attack.py                 # Replay attack simulation
│   ├── forgery_attack.py                # Signature forgery simulation
│   ├── double_spending.py               # Double-spending simulation
│   └── mitm_attack.py                   # Man-in-the-middle simulation
├── benchmark/                           # KeyGen, Sign, Verify, Size, CPU & Blockchain benchmarks
├── Performance_and_Scalability_Evaluation/  # TPS, latency, propagation & storage growth scripts
├── analysis/                            # Statistical & summary scripts
├── network/                             # SimPy network simulation
├── results/                             # Generated CSV datasets & evaluation plots
├── hybrid_crypto.py                     # Standalone HybridUser demo (SECP256k1 + ML-DSA-44)
├── main.py                              # Minimal sign & verify quickstart
├── run_simulation.py                    # Main simulation entrypoint
└── requirements-experimental.txt        # Pinned Python dependencies
```

---

## Installation

### 1. System Prerequisites (`liboqs`)

This project requires the **Open Quantum Safe (`liboqs`)** C library installed on your system (Linux / WSL2 recommended):

```bash
git clone --depth 1 https://github.com/open-quantum-safe/liboqs.git
cmake -S liboqs -B liboqs/build -DBUILD_SHARED_LIBS=ON
cmake --build liboqs/build --parallel $(nproc)
sudo cmake --install liboqs/build
sudo ldconfig
```

### 2. Python Environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements-experimental.txt
```

---

## Quick Start

### Run the Hybrid Signature Demo

```bash
python main.py
```

### Run Unit & Component Tests

```bash
python test_keys.py
python test_ecdsa.py
python test_dilithium.py
python test_hybrid.py
python test_blockchain.py
```

### Run Benchmarks & Security Ablation

```bash
# Full cryptographic comparison (ECDSA vs ML-DSA-65 vs Hybrid)
python -m benchmark.full_comparison

# Security protocol ablation suite
python -m security.ablation.run_ablation

# Phased network migration simulation
python -m migration.migration_simulation
```

### EVM Contract Compilation & Testing

```bash
python evm/compile_contract.py
python evm/test_evm.py
```

---

## Author

**Md. Tanvir Hasan**  
GitHub: [@Tanvir4n](https://github.com/Tanvir4n)
