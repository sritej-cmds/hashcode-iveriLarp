import argparse
import csv
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--baseline", type=Path, required=True)
parser.add_argument("--project", type=Path, default=Path("."))
parser.add_argument("--output", type=Path,
                    default=Path("benchmarks/historical_results.csv"))
args = parser.parse_args()

rows = []

# Historical RESTler configurations
for method in ("standard", "enriched"):
    for path in sorted(
        (args.baseline / method).rglob("testing_summary.json")
    ):
        data = json.loads(path.read_text())
        rows.append({
            "method": method,
            "run": path.relative_to(args.baseline).parts[1],
            "requests": sum(data["total_requests_sent"].values()),
            "coverage": data.get("final_spec_coverage"),
            "rendered": data.get("rendered_requests"),
            "restler_bug_buckets": sum(
                data.get("bug_buckets", {}).values()
            ),
            "restler_reproduced_buckets": sum(
                data.get("reproducible_bug_buckets", {}).values()
            ),
            "count_source": "RESTler engine summary",
            "source": str(path.relative_to(args.baseline))
        })

# Historical iveriLarp experiments
for path in sorted(
    (args.project / "artifacts/llm_budget_loop")
    .rglob("loop_report.json")
):
    data = json.loads(path.read_text())
    http = data.get("http") or {}
    requests = http.get("requests", 0)
    successful = http.get("2xx")

    rows.append({
        "method": "iveriLarp",
        "run": path.parent.name,
        "budget_seconds": data.get("budget_s"),
        "elapsed_seconds": data.get("elapsed_s"),
        "requests": requests,
        "2xx": successful,
        "4xx": http.get("4xx"),
        "5xx": http.get("5xx"),
        "network_errors": http.get("network_errors"),
        "success_pct": (
            round(100 * successful / requests, 2)
            if requests and successful is not None else None
        ),
        "endpoint_labels": http.get("endpoints"),
        "iverilarp_reproduced_5xx": data.get(
            "reproducible_5xx_leads"
        ),
        "count_source": "iveriLarp loop report",
        "source": str(path)
    })

fields = [
    "method", "run", "budget_seconds", "elapsed_seconds",
    "requests", "2xx", "4xx", "5xx", "network_errors",
    "success_pct", "coverage", "rendered",
    "endpoint_labels", "restler_bug_buckets",
    "restler_reproduced_buckets",
    "iverilarp_reproduced_5xx", "count_source", "source"
]

args.output.parent.mkdir(parents=True, exist_ok=True)

with args.output.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print(f"Collected {len(rows)} historical runs")
print(f"Saved to {args.output}")
