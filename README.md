# VantaCore

**Systems Engineering · Compilers · Runtimes · Infrastructure**

Building software where correctness, performance, and explicit behavior matter.

## Engineering domains

### Compilers, execution & GPU performance

- **[SINGULARITY](https://github.com/vantacorehq/singularity)** — native x86-64 JIT compiler with validated IR, optimization passes, register caching, and differential execution tests.
- **[warpforge](https://github.com/vantacorehq/warpforge)** — CUDA C++ memory-access analysis, warp-divergence modeling, and executable GPU kernel benchmarks.
- **[vanta-sift](https://github.com/vantacorehq/vanta-sift)** — high-performance byte search with SIMD paths and memory-boundary tests.

### Concurrency, memory & storage

- **[epoch-map](https://github.com/vantacorehq/epoch-map)** — concurrent hash map with epoch-based memory reclamation.
- **[nexus-wal](https://github.com/vantacorehq/nexus-wal)** — write-ahead log with checksummed records, recovery logic, and filesystem crash-recovery tests.
- **[vanta-alloc](https://github.com/vantacorehq/vanta-alloc)** — allocator and memory-management implementation.
- **[pageclock](https://github.com/vantacorehq/pageclock)** — page-replacement implementation with deterministic workload testing.
- **[zig-ringbuf](https://github.com/vantacorehq/zig-ringbuf)** — ring-buffer data structure implemented in Zig.
- **[zwrap](https://github.com/vantacorehq/zwrap)** — dependency-free Rust implementation of DEFLATE, zlib, and gzip, with parser fuzz targets.

### Networking, observability & data security

- **[netscope](https://github.com/vantacorehq/netscope)** — Linux network observability using eBPF, terminal dashboards, and Prometheus metrics.
- **[traceveil](https://github.com/vantacorehq/traceveil)** — trace processing with explicit timestamp handling and boundary-focused tests.
- **[RedactProxy](https://github.com/vantacorehq/RedactProxy)** — proxy-side PII and secret redaction for LLM API traffic.
- **[anchor](https://github.com/vantacorehq/anchor)** — filesystem integrity monitoring with versioned SHA-256 baselines and drift detection.
- **[ChangeProof](https://github.com/vantacorehq/ChangeProof)** — change verification and integrity tooling.

### Verification, optimization & financial systems

- **[stateforge](https://github.com/vantacorehq/stateforge)** — Haskell explicit-state model checker with invariant checking, deadlock analysis, and replayable counterexamples.
- **[NIHIL](https://github.com/vantacorehq/NIHIL)** — finite-domain constraint solver with propagation, bounded search, and linear branch-and-bound optimization.
- **[clob](https://github.com/vantacorehq/clob)** — C++ limit-order-book engine with price-time priority and integer tick accounting.
- **[folio](https://github.com/vantacorehq/folio)** — append-only double-entry journal with balanced-entry validation and recovery.
- **[gridlock](https://github.com/vantacorehq/gridlock)** — queued RTGS settlement with liquidity constraints and batch optimization.
- **[COSTGRAPH](https://github.com/vantacorehq/costgraph)** — deterministic cost attribution with exact integer allocation and auditable operation-level reports.

### Engineering operations

- **[orders](https://github.com/vantacorehq/orders)** — engineering intake and project-scoping workflow.

## Languages

Rust · C · C++ · Zig · Haskell · Python · x86-64 Assembly

## Engineering principles

Correctness is tested at boundaries, under contention, and across failure paths. Performance claims are tied to reproducible workloads. Implementations are documented at the level required for independent use and integration.

![Engineering activity](assets/engineering-stats.svg)

## Engineering inquiries

For scoped engineering work, use the **[engineering intake](https://github.com/vantacorehq/orders)** or contact **[Telegram](https://t.me/vantacode_rs)**.

A useful brief defines expected behavior, target environment, constraints, acceptance criteria, and deadline. Never submit credentials, private keys, seed phrases, or production secrets in public issues.

## Security

For vulnerability reports and responsible disclosure, see [SECURITY.md](SECURITY.md).

## Elsewhere

[All repositories](https://github.com/vantacorehq?tab=repositories) · [X](https://x.com/vantacorehq)
