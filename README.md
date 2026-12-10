# VANTACORE

### SYSTEMS ENGINEERING

Independent software engineering focused on systems, storage, concurrency, observability, developer infrastructure, and security.

The work is implementation-led: explicit invariants, bounded resource use, deterministic behavior, failure handling, and tests that exercise the actual code paths.

## SELECTED WORK

### Systems, storage & performance

- **[epoch-map](https://github.com/vantacorehq/epoch-map)** — fixed-capacity concurrent hash map with epoch-based reclamation and `no_std` support.
- **[NEXUS-WAL](https://github.com/vantacorehq/nexus-wal)** — write-ahead log with recovery, checksums, and crash-consistency testing.
- **[pageclock](https://github.com/vantacorehq/pageclock)** — clock-sweep buffer pool for fixed-size pages, with pinning and dirty-page tracking.
- **[vanta-alloc](https://github.com/vantacorehq/vanta-alloc)** — virtual-memory-backed bump allocator with an atomic allocation cursor.
- **[zig-ringbuf](https://github.com/vantacorehq/zig-ringbuf)** — bounded SPSC ring buffer and caller-backed arena in Zig.
- **[zwrap](https://github.com/vantacorehq/zwrap)** — native Rust DEFLATE implementation with raw, zlib, and gzip formats.

### Reliability, data & security

- **[ANCHOR](https://github.com/vantacorehq/anchor)** — file-integrity baselines, parallel hashing, and change reports.
- **[Folio](https://github.com/vantacorehq/folio)** — append-only double-entry journal with balanced-entry validation and recovery.
- **[GRIDLOCK](https://github.com/vantacorehq/gridlock)** — queued RTGS settlement with liquidity constraints and exact batch optimization.
- **[RedactProxy](https://github.com/vantacorehq/RedactProxy)** — privacy proxy for masking sensitive data in LLM API traffic, including streamed responses.
- **[ChangeProof](https://github.com/vantacorehq/ChangeProof)** — change verification through Git snapshots, regression checks, and evidence reports.
- **[NIHIL](https://github.com/vantacorehq/NIHIL)** — finite-domain constraint solver with propagation and branch-and-bound optimization.

### Observability, tooling & execution

- **[NetScope](https://github.com/vantacorehq/netscope)** — Linux TCP/UDP observability using eBPF, a terminal UI, and Prometheus metrics.
- **[vanta-sift](https://github.com/vantacorehq/vanta-sift)** — byte and text search using x86-64 assembly with a C interface.
- **[CLOB](https://github.com/vantacorehq/clob)** — C++ limit-order-book engine with price-time priority and integer ticks.
- **[orders](https://github.com/vantacorehq/orders)** — engineering inquiry and paid-work intake.

## ENGINEERING PRINCIPLES

- Correctness before throughput; measure performance rather than assume it.
- Explicit ownership, concurrency, and durability contracts.
- Bounded inputs and predictable failure behavior.
- Portable interfaces where the underlying platform permits them.
- Tests for edge cases, recovery paths, and regression-prone behavior.

## ENGINEERING INQUIRIES

For scoped systems, infrastructure, developer-tooling, or automation work, contact me on **Telegram: [@vantacode_rs](https://t.me/vantacode_rs)**.

A useful first message includes the problem, expected behavior, relevant environment or API, constraints, and a realistic deadline. Do not send credentials, seed phrases, private keys, or production secrets.

The [engineering inquiry page](https://github.com/vantacorehq/orders) describes the intake process.

## SECURITY

For vulnerability reports and responsible disclosure, see [SECURITY.md](SECURITY.md).

## LINKS

- [All repositories](https://github.com/vantacorehq?tab=repositories)
- [X](https://x.com/vantacorehq)
