# Linux VM Pilot — 28 December 2026

Environment: Ubuntu ARM64 VM on Apple M4.
Ollama inference runs on the Mac through an SSH tunnel.

RESTler version: 9.3.1
Search strategy: bfs-fast
iveriLarp commit: 60ba5e9
Target: local crAPI
Specification: 43 operations, excluding binary QR endpoint.

RESTler terminated after sequence collection exhaustion.
Its results analyzer failed to parse some network logs.

iveriLarp completed approximately its full time budget.
Its internal report omitted nine lead-reproduction requests.

Both tools were independently measured using crAPI gateway logs.

Limitations:
- One trial per approach.
- Different actual execution durations.
- Authentication equivalence not established.
- Gateway counts exclude attempts that never reach the gateway.
- Bug bucket definitions are not directly comparable.
- Confirmed vulnerabilities have not been independently established.
- Full RESTLess methodology has not been benchmarked.

These results are preliminary, not research-grade conclusions.
