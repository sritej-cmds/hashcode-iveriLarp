# Linux Benchmark Protocol

## Tools
- Original Microsoft RESTler
- Original Sunsunk RESTLess methodology
- iveriLarp

Record exact repository revisions and tool versions.

## Experimental conditions
- Same isolated local crAPI deployment
- Same underlying API specification
- Equivalent authentication and test identities
- 300-second wall-clock budget
- Five independent trials per approach
- Reset target state before every trial
- Include LLM inference time
- Record failed and incomplete trials

## Metrics
- Total attempted HTTP requests
- HTTP 2xx responses
- Successful-response rate
- Successful responses per second
- Canonical OpenAPI operation coverage
- Reproducible failure leads
- Independently confirmed unique findings

Count network failures, cleanup and validation traffic
consistently. Do not equate error buckets with confirmed bugs.

## Historical results
Historical Mac results are preliminary.
The standard RESTler run inspected used version 9.1.1
and bfs-fast mode, not fuzz-lean.

Historical engine request counts disagree with the
counts embedded in iveriLarp reports.

Do not use these historical measurements as a verified
comparison against the original RESTLess implementation.

## Evaluation
Populate linux_results.csv with verified measurements.
Run:

python benchmarks/evaluate.py benchmarks/linux_results.csv
