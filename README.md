# VantaCore

**Independent software engineering**

Systems · Infrastructure · Financial technology · Security · Data

VantaCore builds practical software systems with an emphasis on correctness, explicit behavior, and engineering that can be inspected, tested, and integrated.

## Selected work

### Systems and runtimes

- **[SINGULARITY](https://github.com/vantacorehq/singularity)** — native x86-64 JIT compiler with validated IR, optimization passes, and differential execution tests.
- **[nexus-wal](https://github.com/vantacorehq/nexus-wal)** — write-ahead log with checksummed records, recovery logic, and crash-recovery testing.
- **[epoch-map](https://github.com/vantacorehq/epoch-map)** — concurrent hash map using epoch-based memory reclamation.
- **[vanta-alloc](https://github.com/vantacorehq/vanta-alloc)** — Rust bump allocator backed by native virtual memory, with aligned atomic allocation.
- **[pageclock](https://github.com/vantacorehq/pageclock)** — fixed-frame clock-sweep buffer pool with pin tracking, dirty-page writeback, and checksums.
- **[zig-ringbuf](https://github.com/vantacorehq/zig-ringbuf)** — bounded SPSC ring buffer and caller-backed bump arena in Zig.
- **[zwrap](https://github.com/vantacorehq/zwrap)** — dependency-free DEFLATE, zlib, and gzip implementation with parser fuzz targets.
- **[vanta-sift](https://github.com/vantacorehq/vanta-sift)** — Linux x86-64 byte-search engine with GNU Assembly, SIMD scanning, and a streaming CLI.
- **[warpforge](https://github.com/vantacorehq/warpforge)** — CUDA memory-access analysis, warp-divergence modeling, and executable kernel benchmarks.

### Financial and data systems

- **[COSTGRAPH](https://github.com/vantacorehq/costgraph)** — deterministic cost attribution with exact integer allocation and auditable operation-level reports.
- **[clob](https://github.com/vantacorehq/clob)** — limit-order-book engine implementing price-time priority and integer tick accounting.
- **[folio](https://github.com/vantacorehq/folio)** — append-only double-entry journal with balanced-entry validation and recovery.
- **[gridlock](https://github.com/vantacorehq/gridlock)** — queued RTGS settlement with liquidity constraints and batch optimization.
- **[NIHIL](https://github.com/vantacorehq/NIHIL)** — finite-domain constraint solver with propagation, bounded search, and branch-and-bound optimization.
- **[stateforge](https://github.com/vantacorehq/stateforge)** — explicit-state model checker with invariant checking, deadlock analysis, and replayable counterexamples.

### Infrastructure, observability and security

- **[netscope](https://github.com/vantacorehq/netscope)** — Linux network observability using eBPF, terminal dashboards, and Prometheus metrics.
- **[Traceveil](https://github.com/vantacorehq/Traceveil)** — streaming network-flow reconstruction, traffic analytics, anomaly detection, and graph exports.
- **[RedactProxy](https://github.com/vantacorehq/RedactProxy)** — proxy-side PII and secret redaction for LLM API traffic.
- **[anchor](https://github.com/vantacorehq/anchor)** — filesystem integrity monitoring with versioned SHA-256 baselines and drift detection.
- **[ChangeProof](https://github.com/vantacorehq/ChangeProof)** — change verification and integrity tooling.

### Workflow automation

- **[MIMIC](https://github.com/vantacorehq/Mimic)** — controlled business-workflow runtime with dependency validation, simulation, approval gates, specialist agents, and an auditable event trail.
- **[orders](https://github.com/vantacorehq/orders)** — structured engineering intake with a local brief validator.

## Engineering approach

- Correctness is evaluated at boundaries, under contention, and across failure paths.
- Financial and resource-sensitive calculations use explicit accounting and deterministic representations.
- Performance work is tied to reproducible workloads rather than unsupported claims.
- Projects are developed as usable software: implementation, tests, documentation, and automation.

## Technology

Rust · C · C++ · Zig · Haskell · Python · x86-64 Assembly

## Work with VantaCore

For a scoped engineering request, start with the **[engineering intake](https://github.com/vantacorehq/orders)**.

For direct contact and project discussions, message **[VantaCore on Telegram](https://t.me/vantacode_rs)**.

A useful brief includes the problem, expected behavior, target environment, constraints, and acceptance criteria. Do not include credentials, private keys, seed phrases, or production secrets in public issues.

For vulnerability reports and responsible disclosure, see **[SECURITY.md](SECURITY.md)**.

---

[Repositories](https://github.com/vantacorehq?tab=repositories) · [Telegram](https://t.me/vantacode_rs) · [X](https://x.com/vantacorehq)
