import csv
import argparse
from collections import defaultdict
from statistics import mean, stdev

parser = argparse.ArgumentParser()
parser.add_argument("results")
args = parser.parse_args()

with open(args.results, newline="") as f:
    rows = list(csv.DictReader(f))

if not rows:
    raise SystemExit("No benchmark results available.")

groups = defaultdict(list)
seen = set()

for row in rows:
    key = (row["method"], row["trial"])
    if key in seen:
        raise SystemExit(f"Duplicate trial: {key}")
    seen.add(key)

    requests = int(row["requests"])
    successful = int(row["2xx"])
    elapsed = float(row["elapsed_seconds"])

    if requests < 0 or not 0 <= successful <= requests or elapsed <= 0:
        raise SystemExit(f"Invalid measurements: {key}")

    row["success_pct"] = (
        100 * successful / requests if requests else None
    )
    row["requests_per_second"] = requests / elapsed
    row["success_per_second"] = successful / elapsed

    groups[row["method"]].append(row)

def summarize(values):
    values = [float(v) for v in values if v not in ("", None)]
    if not values:
        return "N/A"
    if len(values) == 1:
        return f"{values[0]:.2f}"
    return f"{mean(values):.2f} +/- {stdev(values):.2f}"

metrics = [
    ("Requests", "requests"),
    ("Elapsed seconds", "elapsed_seconds"),
    ("Successful responses", "2xx"),
    ("Success rate (%)", "success_pct"),
    ("Requests/sec", "requests_per_second"),
    ("Successful responses/sec", "success_per_second"),
    ("Operations covered (%)", "coverage_pct"),
    ("Confirmed unique bugs", "confirmed_bugs"),
]

methods = list(groups)

print(f"{'Metric':<30}", end="")
for method in methods:
    print(f"{method:<24}", end="")
print()

print("-" * (30 + 24 * len(methods)))

for label, metric in metrics:
    print(f"{label:<30}", end="")
    for method in methods:
        values = [r.get(metric) for r in groups[method]]
        print(f"{summarize(values):<24}", end="")
    print()

print("\nTrials:")
for method, runs in groups.items():
    print(f"{method}: {len(runs)}")

print("\nValues are mean +/- sample standard deviation.")
print("Missing metrics are reported as N/A.")
print("Comparability depends on consistent measurement and trial setup.")
