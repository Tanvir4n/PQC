"""
benchmark/benchmark_cpu.py
============================================================

Hybrid ECDSA + ML-DSA-65 Transaction Benchmark

Existing project modules:
    crypto.ecdsa_module.ECDSAModule
    crypto.dilithium_module.DilithiumModule

Measured metrics:
    - Execution time
    - Throughput (TPS)
    - Average transaction latency
    - Process CPU utilization
    - CPU utilization variation
    - Successful transaction count

Experimental design:
    - Keys are generated ONCE before the workload.
    - Each transaction performs:
          ECDSA signing
          ML-DSA signing
          ECDSA verification
          ML-DSA verification
    - CPU utilization is sampled continuously.
    - Each transaction size is repeated multiple times.
    - Mean and standard deviation are reported.

Environment:
    Local WSL2 Ubuntu environment
"""

import os
import sys
import time
import csv
import statistics
import threading


# ============================================================
# OPTIONAL / REQUIRED LIBRARIES
# ============================================================

import psutil


# ============================================================
# PROJECT ROOT
# ============================================================

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


# ============================================================
# EXISTING CRYPTOGRAPHIC MODULES
# ============================================================

from crypto.ecdsa_module import ECDSAModule
from crypto.dilithium_module import DilithiumModule


# ============================================================
# EXPERIMENT CONFIGURATION
# ============================================================

TRANSACTION_COUNTS = [
    100,
    500,
    1000,
    5000,
    10000
]

REPETITIONS = 5

# CPU sampling interval in seconds.
CPU_SAMPLE_INTERVAL = 0.05


# ============================================================
# CPU MONITOR
# ============================================================

class CPUMonitor:
    """
    Continuously measures CPU utilization of this Python process.

    This avoids relying on a single instantaneous
    psutil.cpu_percent() reading, which can produce unreliable
    values for short workloads.
    """

    def __init__(self, interval=0.05):

        self.interval = interval

        self.samples = []

        self.running = False

        self.thread = None

        self.process = psutil.Process(
            os.getpid()
        )

    def _monitor(self):

        while self.running:

            try:

                cpu = self.process.cpu_percent(
                    interval=self.interval
                )

                self.samples.append(
                    float(cpu)
                )

            except Exception:

                break

    def start(self):

        self.samples = []

        self.running = True

        # Initialize psutil's internal measurement.
        self.process.cpu_percent(
            interval=None
        )

        self.thread = threading.Thread(
            target=self._monitor,
            daemon=True
        )

        self.thread.start()

    def stop(self):

        self.running = False

        if self.thread is not None:

            self.thread.join(
                timeout=2.0
            )

    def get_statistics(self):

        if not self.samples:

            return {
                "mean": 0.0,
                "std": 0.0,
                "min": 0.0,
                "max": 0.0,
                "samples": 0
            }

        if len(self.samples) > 1:

            std_value = statistics.stdev(
                self.samples
            )

        else:

            std_value = 0.0

        return {

            "mean": statistics.mean(
                self.samples
            ),

            "std": std_value,

            "min": min(
                self.samples
            ),

            "max": max(
                self.samples
            ),

            "samples": len(
                self.samples
            )
        }


# ============================================================
# CRYPTOGRAPHIC INITIALIZATION
# ============================================================

def initialize_crypto():

    print()
    print("=" * 80)
    print("INITIALIZING CRYPTOGRAPHIC MODULES")
    print("=" * 80)

    # --------------------------------------------------------
    # ECDSA
    # --------------------------------------------------------

    ecdsa = ECDSAModule()

    ecdsa.generate_keys()

    # --------------------------------------------------------
    # ML-DSA-65
    # --------------------------------------------------------

    dilithium = DilithiumModule(
        alg_name="ML-DSA-65"
    )

    dilithium.generate_keys()

    # --------------------------------------------------------
    # Key size information
    # --------------------------------------------------------

    print(
        "ECDSA algorithm      : secp256k1"
    )

    print(
        "PQC algorithm        : ML-DSA-65"
    )

    print(
        f"ECDSA public key     : "
        f"{ecdsa.public_key_size()} bytes"
    )

    print(
        f"ECDSA private key    : "
        f"{ecdsa.private_key_size()} bytes"
    )

    print(
        f"ML-DSA public key    : "
        f"{dilithium.public_key_size()} bytes"
    )

    print(
        f"ML-DSA private key   : "
        f"{dilithium.private_key_size()} bytes"
    )

    print(
        "\nCryptographic initialization completed."
    )

    return ecdsa, dilithium


# ============================================================
# CRYPTOGRAPHIC SELF-TEST
# ============================================================

def cryptographic_self_test(
    ecdsa,
    dilithium
):

    print()
    print("=" * 80)
    print("CRYPTOGRAPHIC SELF-TEST")
    print("=" * 80)

    message = (
        b"Hybrid Blockchain Transaction"
    )

    # --------------------------------------------------------
    # ECDSA
    # --------------------------------------------------------

    ecdsa_signature = ecdsa.sign(
        message
    )

    ecdsa_valid = ecdsa.verify(
        message,
        ecdsa_signature
    )

    # --------------------------------------------------------
    # ML-DSA
    # --------------------------------------------------------

    dilithium_signature = dilithium.sign(
        message
    )

    dilithium_valid = dilithium.verify(
        message,
        dilithium_signature
    )

    # --------------------------------------------------------
    # Print
    # --------------------------------------------------------

    print(
        f"ECDSA verification   : "
        f"{ecdsa_valid}"
    )

    print(
        f"ML-DSA verification   : "
        f"{dilithium_valid}"
    )

    print(
        f"ECDSA signature size : "
        f"{len(ecdsa_signature)} bytes"
    )

    print(
        f"ML-DSA signature size : "
        f"{len(dilithium_signature)} bytes"
    )

    print(
        f"Hybrid signature size : "
        f"{len(ecdsa_signature) + len(dilithium_signature)} bytes"
    )

    if not ecdsa_valid:

        raise RuntimeError(
            "ECDSA self-test failed."
        )

    if not dilithium_valid:

        raise RuntimeError(
            "ML-DSA self-test failed."
        )

    print(
        "\nCryptographic self-test PASSED."
    )


# ============================================================
# TRANSACTION PROCESSING
# ============================================================

def process_transactions(
    num_transactions,
    ecdsa,
    dilithium
):
    """
    Process a batch of hybrid transactions.

    For every transaction:

        1. ECDSA sign
        2. ML-DSA sign
        3. Construct hybrid signature
        4. ECDSA verify
        5. ML-DSA verify
        6. Accept only if both verify successfully
    """

    successful = 0

    message = (
        b"Hybrid Blockchain Transaction"
    )

    for _ in range(
        num_transactions
    ):

        # ====================================================
        # ECDSA SIGN
        # ====================================================

        ecdsa_signature = ecdsa.sign(
            message
        )

        # ====================================================
        # ML-DSA SIGN
        # ====================================================

        dilithium_signature = dilithium.sign(
            message
        )

        # ====================================================
        # HYBRID SIGNATURE
        # ====================================================

        hybrid_signature = (
            ecdsa_signature
            + dilithium_signature
        )

        # Prevent accidental unused-result handling.
        if not hybrid_signature:

            raise RuntimeError(
                "Empty hybrid signature."
            )

        # ====================================================
        # ECDSA VERIFY
        # ====================================================

        ecdsa_valid = ecdsa.verify(
            message,
            ecdsa_signature
        )

        # ====================================================
        # ML-DSA VERIFY
        # ====================================================

        dilithium_valid = dilithium.verify(
            message,
            dilithium_signature
        )

        # ====================================================
        # HYBRID TRANSACTION VALIDATION
        # ====================================================

        if (
            ecdsa_valid
            and dilithium_valid
        ):

            successful += 1

    return successful


# ============================================================
# SINGLE BENCHMARK RUN
# ============================================================

def run_single_benchmark(
    num_transactions,
    ecdsa,
    dilithium
):

    # --------------------------------------------------------
    # CPU monitor
    # --------------------------------------------------------

    monitor = CPUMonitor(
        interval=CPU_SAMPLE_INTERVAL
    )

    # Give the monitor thread time to initialize.
    time.sleep(0.10)

    monitor.start()

    # --------------------------------------------------------
    # Start benchmark timer
    # --------------------------------------------------------

    start_time = time.perf_counter()

    # --------------------------------------------------------
    # Run transaction workload
    # --------------------------------------------------------

    successful = process_transactions(
        num_transactions,
        ecdsa,
        dilithium
    )

    # --------------------------------------------------------
    # Stop timer
    # --------------------------------------------------------

    elapsed_seconds = (
        time.perf_counter()
        - start_time
    )

    # --------------------------------------------------------
    # Stop CPU monitor
    # --------------------------------------------------------

    monitor.stop()

    cpu_stats = (
        monitor.get_statistics()
    )

    # ========================================================
    # PERFORMANCE METRICS
    # ========================================================

    execution_time_ms = (
        elapsed_seconds
        * 1000.0
    )

    if elapsed_seconds > 0:

        tps = (
            num_transactions
            / elapsed_seconds
        )

    else:

        tps = 0.0

    latency_ms = (
        execution_time_ms
        / num_transactions
    )

    success_rate = (
        successful
        / num_transactions
        * 100.0
    )

    return {

        "transactions":
            num_transactions,

        "successful":
            successful,

        "success_rate_percent":
            success_rate,

        "execution_time_ms":
            execution_time_ms,

        "tps":
            tps,

        "latency_ms":
            latency_ms,

        "cpu_mean_percent":
            cpu_stats["mean"],

        "cpu_std_percent":
            cpu_stats["std"],

        "cpu_min_percent":
            cpu_stats["min"],

        "cpu_max_percent":
            cpu_stats["max"],

        "cpu_samples":
            cpu_stats["samples"]
    }


# ============================================================
# AGGREGATE REPETITIONS
# ============================================================

def aggregate_results(
    results
):

    def mean_value(key):

        return statistics.mean(
            r[key]
            for r in results
        )

    def std_value(key):

        values = [
            r[key]
            for r in results
        ]

        if len(values) < 2:

            return 0.0

        return statistics.stdev(
            values
        )

    return {

        "transactions":
            results[0]["transactions"],

        "successful_mean":
            mean_value(
                "successful"
            ),

        "success_rate_mean":
            mean_value(
                "success_rate_percent"
            ),

        "execution_time_ms_mean":
            mean_value(
                "execution_time_ms"
            ),

        "execution_time_ms_std":
            std_value(
                "execution_time_ms"
            ),

        "tps_mean":
            mean_value(
                "tps"
            ),

        "tps_std":
            std_value(
                "tps"
            ),

        "latency_ms_mean":
            mean_value(
                "latency_ms"
            ),

        "latency_ms_std":
            std_value(
                "latency_ms"
            ),

        "cpu_mean_percent":
            mean_value(
                "cpu_mean_percent"
            ),

        "cpu_between_run_std":
            std_value(
                "cpu_mean_percent"
            ),

        "cpu_sample_std_mean":
            mean_value(
                "cpu_std_percent"
            ),

        "cpu_min":
            min(
                r["cpu_min_percent"]
                for r in results
            ),

        "cpu_max":
            max(
                r["cpu_max_percent"]
                for r in results
            ),

        "cpu_samples_mean":
            mean_value(
                "cpu_samples"
            )
    }


# ============================================================
# SAVE CSV
# ============================================================

def save_results(
    results
):

    results_directory = os.path.join(
        PROJECT_ROOT,
        "results"
    )

    os.makedirs(
        results_directory,
        exist_ok=True
    )

    output_file = os.path.join(
        results_directory,
        "hybrid_cpu_benchmark.csv"
    )

    if not results:

        return output_file

    fieldnames = list(
        results[0].keys()
    )

    with open(
        output_file,
        "w",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        writer.writerows(
            results
        )

    return output_file


# ============================================================
# PRINT FINAL TABLE
# ============================================================

def print_final_table(
    results
):

    print()
    print("=" * 100)
    print("FINAL BENCHMARK RESULTS")
    print("=" * 100)

    header = (
        f"{'TX':>8}"
        f"{'Success %':>12}"
        f"{'CPU %':>12}"
        f"{'CPU SD':>12}"
        f"{'TPS':>14}"
        f"{'TPS SD':>14}"
        f"{'Latency ms':>16}"
    )

    print(header)

    print("-" * 100)

    for result in results:

        print(
            f"{result['transactions']:>8,}"
            f"{result['success_rate_mean']:>12.2f}"
            f"{result['cpu_mean_percent']:>12.2f}"
            f"{result['cpu_between_run_std']:>12.2f}"
            f"{result['tps_mean']:>14.2f}"
            f"{result['tps_std']:>14.2f}"
            f"{result['latency_ms_mean']:>16.6f}"
        )

    print("=" * 100)


# ============================================================
# MAIN
# ============================================================

def main():

    print()
    print("=" * 100)
    print(
        "HYBRID ECDSA + ML-DSA-65 "
        "TRANSACTION BENCHMARK"
    )
    print("=" * 100)

    print(
        f"Project root          : "
        f"{PROJECT_ROOT}"
    )

    print(
        f"CPU sampling interval : "
        f"{CPU_SAMPLE_INTERVAL:.3f} s"
    )

    print(
        f"Repetitions            : "
        f"{REPETITIONS}"
    )

    print(
        f"Transaction counts     : "
        f"{TRANSACTION_COUNTS}"
    )

    print("=" * 100)

    # ========================================================
    # INITIALIZE CRYPTO
    # ========================================================

    ecdsa, dilithium = (
        initialize_crypto()
    )

    # ========================================================
    # CRYPTO SELF-TEST
    # ========================================================

    cryptographic_self_test(
        ecdsa,
        dilithium
    )

    # ========================================================
    # BENCHMARK
    # ========================================================

    all_results = []

    for tx_count in TRANSACTION_COUNTS:

        print()
        print("=" * 100)

        print(
            f"BENCHMARKING "
            f"{tx_count:,} TRANSACTIONS"
        )

        print("=" * 100)

        repetition_results = []

        for run_number in range(
            1,
            REPETITIONS + 1
        ):

            result = (
                run_single_benchmark(
                    tx_count,
                    ecdsa,
                    dilithium
                )
            )

            repetition_results.append(
                result
            )

            print(
                f"Run {run_number}/{REPETITIONS} | "
                f"Time: "
                f"{result['execution_time_ms']:.3f} ms | "
                f"TPS: "
                f"{result['tps']:.2f} | "
                f"Latency: "
                f"{result['latency_ms']:.6f} ms | "
                f"CPU: "
                f"{result['cpu_mean_percent']:.2f}% | "
                f"CPU samples: "
                f"{result['cpu_samples']}"
            )

        # ====================================================
        # AGGREGATE
        # ====================================================

        aggregated = (
            aggregate_results(
                repetition_results
            )
        )

        all_results.append(
            aggregated
        )

        print()
        print("Aggregated result:")

        print(
            f"Mean execution time : "
            f"{aggregated['execution_time_ms_mean']:.3f} ms "
            f"± "
            f"{aggregated['execution_time_ms_std']:.3f}"
        )

        print(
            f"Mean TPS            : "
            f"{aggregated['tps_mean']:.2f} "
            f"± "
            f"{aggregated['tps_std']:.2f}"
        )

        print(
            f"Mean latency        : "
            f"{aggregated['latency_ms_mean']:.6f} ms "
            f"± "
            f"{aggregated['latency_ms_std']:.6f}"
        )

        print(
            f"Mean CPU            : "
            f"{aggregated['cpu_mean_percent']:.2f}% "
            f"± "
            f"{aggregated['cpu_between_run_std']:.2f}%"
        )

        print(
            f"CPU range           : "
            f"{aggregated['cpu_min']:.2f}% - "
            f"{aggregated['cpu_max']:.2f}%"
        )

        print(
            f"Mean CPU samples    : "
            f"{aggregated['cpu_samples_mean']:.1f}"
        )

        print(
            f"Success rate        : "
            f"{aggregated['success_rate_mean']:.2f}%"
        )

    # ========================================================
    # SAVE RESULTS
    # ========================================================

    output_file = save_results(
        all_results
    )

    # ========================================================
    # FINAL TABLE
    # ========================================================

    print_final_table(
        all_results
    )

    print()
    print(
        "Raw CSV results:"
    )

    print(
        output_file
    )

    print()
    print(
        "Benchmark completed successfully."
    )


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":

    main()
