import argparse
import re
import json
from collections import Counter
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("logfile", type=Path)
parser.add_argument("--client-ip", required=True)
args = parser.parse_args()

pattern = re.compile(
    r'^(\S+) .*? "(.*?) HTTP/[^"]+" (\d{3})\s'
)

statuses = Counter()

for line in args.logfile.read_text(errors="replace").splitlines():
    match = pattern.match(line)
    if not match:
        continue

    ip, request, status = match.groups()

    if ip != args.client_ip:
        continue

    statuses[int(status)] += 1

total = sum(statuses.values())
successful = sum(n for s, n in statuses.items() if 200 <= s < 300)

result = {
    "gateway_recorded_requests": total,
    "2xx": successful,
    "3xx": sum(n for s, n in statuses.items() if 300 <= s < 400),
    "4xx": sum(n for s, n in statuses.items() if 400 <= s < 500),
    "5xx": sum(n for s, n in statuses.items() if 500 <= s < 600),
    "success_pct": round(100 * successful / total, 2) if total else None,
    "status_codes": dict(sorted(statuses.items()))
}

print(json.dumps(result, indent=2))
