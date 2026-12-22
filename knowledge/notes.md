# Notes - System Design Expansion Part 10 - Ten Classic Mistakes and Monitoring

By Aventure Cloud

- Ten mistakes: busy database, busy front end, chatty I/O (N+1), extraneous fetching, improper instantiation, monolithic persistence, no caching, noisy neighbor, retry storm, synchronous I/O.
- Five monitoring questions: health, availability, performance, security, usage.
- Percentiles (p50/p95/p99) over averages; tail latency compounds across fan-out calls.
- Metrics say something is wrong, traces say where, logs say why.
- Alert on user-felt symptoms (failed payments, error rate), not on CPU alone; too many alerts get ignored.
