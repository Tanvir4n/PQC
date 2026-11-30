import csv


def save_metrics(filename, data):

    with open(filename, "w", newline="") as f:

        writer = csv.writer(f)

        writer.writerow([
            "block_index",
            "num_transactions",
            "block_size"
        ])

        for row in data:
            writer.writerow(row)
