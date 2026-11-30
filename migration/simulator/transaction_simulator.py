"""
Migration Transaction Simulator
Q1 Migration Framework
"""

import os
import sys
import random
import time
import statistics

PROJECT_ROOT = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../.."
    )
)

sys.path.insert(0, PROJECT_ROOT)

from migration.engine.compatibility import CompatibilityEngine


class TransactionSimulator:

    def __init__(self, controller):

        self.controller = controller

        self.engine = CompatibilityEngine()

    def run(self, transactions=1000):

        overall_start = time.perf_counter_ns()

        success = 0
        failed = 0
        compatibility = 0

        sign_times = []
        verify_times = []
        latency_list = []

        for _ in range(transactions):

            sender = self.controller.random_sender()

            receiver = self.controller.random_receiver(sender)

            # -------------------------
            # Signing
            # -------------------------

            start = time.perf_counter_ns()

            tx = sender.create_transaction(

                receiver.node_id

            )

            end = time.perf_counter_ns()

            sign_ms = (end - start) / 1e6

            sign_times.append(sign_ms)

            # -------------------------
            # Compatibility
            # -------------------------

            ok = self.engine.compatible(

                sender.algorithm,

                receiver.algorithm

            )

            if ok:

                compatibility += 1

            # -------------------------
            # Verification
            # -------------------------

            start = time.perf_counter_ns()

            if ok:

                valid = sender.user.verify(tx)

            else:

                valid = False

            end = time.perf_counter_ns()

            verify_ms = (end - start) / 1e6

            verify_times.append(verify_ms)

            latency_list.append(

                sign_ms + verify_ms

            )

            if valid:

                success += 1

            else:

                failed += 1

        overall_end = time.perf_counter_ns()

        execution = (

            overall_end -

            overall_start

        ) / 1e6

        tps = transactions / (

            execution / 1000

        )

        network_latency = execution / transactions

        return {

            "success": success,

            "failed": failed,

            "compatibility_rate":

                compatibility / transactions * 100,

            "success_rate":

                success / transactions * 100,

            "avg_sign":

                statistics.mean(

                    sign_times

                ),

            "avg_verify":

                statistics.mean(

                    verify_times

                ),

            "avg_latency":

                statistics.mean(

                    latency_list

                ),

            "TPS": tps,

            "Latency": network_latency

        }
