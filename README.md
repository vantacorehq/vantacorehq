# VantaCore

**Independent software engineering**

Systems engineering · Infrastructure · Security · Financial technology

VantaCore develops software where correctness, predictable behavior, and measurable engineering matter. The work spans low-level systems, data infrastructure, network observability, and financial software.

[Repositories](https://github.com/vantacorehq?tab=repositories) · [Engineering intake](https://github.com/vantacorehq/orders) · [X](https://x.com/vantacorehq)

[![Profile validation](https://github.com/vantacorehq/vantacorehq/actions/workflows/ci.yml/badge.svg)](https://github.com/vantacorehq/vantacorehq/actions/workflows/ci.yml)

![Engineering activity](assets/engineering-stats.svg)

---

## Selected engineering work

### Systems, runtimes & performance

- **[SINGULARITY](https://github.com/vantacorehq/singularity)** — native x86-64 JIT compiler with validated IR, optimization passes, and differential execution tests.
- **[vanta-sift](https://github.com/vantacorehq/vanta-sift)** — Linux x86-64 byte-search engine combining GNU Assembly, SIMD scanning, and a streaming CLI.
- **[warpforge](https://github.com/vantacorehq/warpforge)** — CUDA memory-access analysis, warp-divergence modeling, and executable kernel benchmarks.
- **[zig-ringbuf](https://github.com/vantacorehq/zig-ringbuf)** — bounded SPSC ring buffer and caller-backed bump arena in Zig.

### Storage, memory & concurrency

- **[nexus-wal](https://github.com/vantacorehq/nexus-wal)** — write-ahead log with checksummed records, recovery logic, and crash-recovery testing.
- **[epoch-map](https://github.com/vantacorehq/epoch-map)** — concurrent hash map using epoch-based memory reclamation.
- **[pageclock](https://github.com/vantacorehq/pageclock)** — fixed-frame clock-sweep buffer pool with pin tracking, dirty-page writeback, and checksums.
- **[vanta-alloc](https://github.com/vantacorehq/vanta-alloc)** — Rust bump allocator backed by native virtual memory, with aligned atomic allocation.
- **[zwrap](https://github.com/vantacorehq/zwrap)** — dependency-free DEFLATE, zlib, and gzip implementation with parser fuzz targets.

### Infrastructure, networking & security

- **[netscope](https://github.com/vantacorehq/netscope)** — Linux network observability using eBPF, terminal dashboards, and Prometheus metrics.
- **[Traceveil](https://github.com/vantacorehq/traceveil)** — streaming network-flow reconstruction, traffic analytics, anomaly detection, and graph exports.
- **[RedactProxy](https://github.com/vantacorehq/RedactProxy)** — proxy-side PII and secret redaction for LLM API traffic.
- **[anchor](https://github.com/vantacorehq/anchor)** — filesystem integrity monitoring with versioned SHA-256 baselines and drift detection.
- **[ChangeProof](https://github.com/vantacorehq/ChangeProof)** — change verification and integrity tooling.

### Financial & data systems

- **[COSTGRAPH](https://github.com/vantacorehq/costgraph)** — deterministic cost attribution with exact integer allocation and auditable operation-level reports.
- **[clob](https://github.com/vantacorehq/clob)** — limit-order-book engine implementing price-time priority and integer tick accounting.
- **[folio](https://github.com/vantacorehq/folio)** — append-only double-entry journal with balanced-entry validation and recovery.
- **[gridlock](https://github.com/vantacorehq/gridlock)** — queued RTGS settlement with liquidity constraints and batch optimization.
- **[NIHIL](https://github.com/vantacorehq/NIHIL)** — finite-domain constraint solver with propagation, bounded search, and branch-and-bound optimization.
- **[stateforge](https://github.com/vantacorehq/stateforge)** — explicit-state model checker with invariant checking, deadlock analysis, and replayable counterexamples.

### Workflow automation

- **[MIMIC](https://github.com/vantacorehq/Mimic)** — controlled business-workflow runtime with dependency validation, simulation, approval gates, specialist agents, and an auditable event trail.
- **[orders](https://github.com/vantacorehq/orders)** — structured engineering intake with a local brief validator.

---

## Engineering principles

- **Correctness first.** Validate boundaries, invariants, contention, and failure paths.
- **Explicit state.** Prefer deterministic representations and inspectable transitions.
- **Measured performance.** Tie optimization claims to reproducible workloads.
- **Operational quality.** Ship implementation alongside tests, documentation, and automation.

## Technology

Rust · C · C++ · Zig · Haskell · Python · x86-64 Assembly

## Engineering inquiries

For a scoped project, submit the problem, expected behavior, target environment, constraints, and acceptance criteria through the **[engineering intake](https://github.com/vantacorehq/orders)**.

For direct discussion: [VantaCore on X](https://x.com/vantacorehq).

For security reports and responsible disclosure, see [SECURITY.md](SECURITY.md).

---

<sub>VantaCore · Independent engineering · [GitHub](https://github.com/vantacorehq) · [X](https://x.com/vantacorehq)</sub>
