# System Design Expansion Part 10 - Ten Classic Mistakes and Monitoring

By Aventure Cloud

Executable checks for N+1 batching, connection pooling, bounded retries, cache-aside, per-tenant quotas, percentiles, availability, and symptom-based alerting.

Fictional data only (NorthHarvest). Offline, standard-library-only Python. No API keys, no cloud resources, nothing deployed. Teaching simulation, not production code.

## Run

```bash
PYTHONPATH=src python3 -m mistakes_monitoring   # demo (14 steps)
python3 eval_gate.py              # eval gate (bypass + reject cases)
python3 -m pytest -q              # tests
```

## Demo output (real run)

```text
Step 1 naive N+1 queries: 51
Step 2 batched queries: 2
Step 3 pool exhausted returns None: True created: 2
Step 4 pool reuse after release: True created still: 2
Step 5 retry delays capped+jittered: [0.324, 0.302, 2.604, 0.579]
Step 6 cache-aside loads for 5 reads: 1
Step 7 noisy-neighbor quota: [True, True, True, False, False] other tenant ok: True
Step 8 mean ms: 199.0 p50: 100 p99: 100
Step 9 slow-page probability 100 calls @1%: 0.634
Step 10 availability % (43m down / 30d): 99.9
Step 11 healthy golden signals: {'page': False, 'reasons': []}
Step 12 user-felt errors page: {'page': True, 'reasons': ['error_rate']}
Step 13 saturation+errors page: {'page': True, 'reasons': ['saturation_with_errors']}
Step 14 cpu-only does not page: False
```

## Eval gate output (real run)

```text
PASS noisy neighbor capped, others unaffected
PASS retry storm bounded by attempt cap + backoff + jitter
PASS pool exhaustion sheds instead of unbounded creation
PASS cpu-only signal does not page a human
PASS user-felt error rate pages
EVAL GATE: PASS
```

## Key ideas

- Ten mistakes: busy database, busy front end, chatty I/O (N+1), extraneous fetching, improper instantiation, monolithic persistence, no caching, noisy neighbor, retry storm, synchronous I/O.
- Five monitoring questions: health, availability, performance, security, usage.
- Percentiles (p50/p95/p99) over averages; tail latency compounds across fan-out calls.
- Metrics say something is wrong, traces say where, logs say why.
- Alert on user-felt symptoms (failed payments, error rate), not on CPU alone; too many alerts get ignored.

## Honest limits

- In-memory simulation: no network, database, broker, or deployment.
- Numbers come from the deterministic demo/tests, not benchmarks.
