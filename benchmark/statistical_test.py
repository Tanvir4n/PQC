import statistics
import subprocess
import pandas as pd

RUNS = 10

sign_times = []
verify_times = []

for i in range(RUNS):

    subprocess.run(["python","benchmark/performance_test.py"])

    df = pd.read_csv("results/performance.csv")

    sign_times.append(df.loc[df.metric=="avg_sign_time","value"].values[0])
    verify_times.append(df.loc[df.metric=="avg_verify_time","value"].values[0])


print("\nStatistical Results")
print("------------------")

print("Sign Mean:", statistics.mean(sign_times))
print("Sign Std:", statistics.stdev(sign_times))

print("Verify Mean:", statistics.mean(verify_times))
print("Verify Std:", statistics.stdev(verify_times))
