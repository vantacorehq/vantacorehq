# VantaCore

**Systems Engineering · Compilers · Runtimes · Infrastructure**

Building software at the boundary of systems, performance, and correctness.

---

## Engineering domains

### Compilers & execution

- **[SINGULARITY](https://github.com/vantacorehq/singularity)** — x86-64 JIT compiler with validated IR, optimization passes, register caching, native code generation, and differential execution tests.
- **[warpforge](https://github.com/vantacorehq/warpforge)** — systems tooling and build infrastructure.
- **[zwrap](https://github.com/vantacorehq/zwrap)** — low-level Zig tooling and systems interfaces.

### Concurrency, memory & storage

- **[epoch-map](https://github.com/vantacorehq/epoch-map)** — concurrent hash map with epoch-based memory reclamation and `no_std` support.
- **[nexus-wal](https://github.com/vantacorehq/nexus-wal)** — write-ahead log with checksummed records, recovery logic, and filesystem crash-recovery tests.
- **[vanta-alloc](https://github.com/vantacorehq/vanta-alloc)** — allocator and memory-management implementation.
- **[pageclock](https://github.com/vantacorehq/pageclock)** — page-replacement implementation with deterministic workload testing.
- **[zig-ringbuf](https://github.com/vantacorehq/zig-ringbuf)** — ring-buffer data structure in Zig.

### Networking, observability & security

- **[netscope](https://github.com/vantacorehq/netscope)** — Linux network observability using eBPF, terminal dashboards, and Prometheus metrics.
- **[traceveil](https://github.com/vantacorehq/traceveil)** — trace processing with explicit timestamp handling and boundary-focused tests.
- **[RedactProxy](https://github.com/vantacorehq/RedactProxy)** — proxy-side data redaction.
- **[NIHIL](https://github.com/vantacorehq/NIHIL)** — security-focused systems project.
- **[anchor](https://github.com/vantacorehq/anchor)** — systems security and reliability tooling.

### Verification, data & financial systems

- **[stateforge](https://github.com/vantacorehq/stateforge)** — Haskell explicit-state model checker with deterministic exploration, invariant checking, deadlock analysis, and replayable counterexamples.
- **[vanta-sift](https://github.com/vantacorehq/vanta-sift)** — high-performance byte searching with SIMD paths and memory-boundary tests.
- **[clob](https://github.com/vantacorehq/clob)** — C++ limit-order-book engine with price-time priority and integer tick accounting.
- **[folio](https://github.com/vantacorehq/folio)** — append-only double-entry journal with balanced-entry validation and recovery.
- **[gridlock](https://github.com/vantacorehq/gridlock)** — queued RTGS settlement with liquidity constraints and batch optimization.
- **[ChangeProof](https://github.com/vantacorehq/ChangeProof)** — change verification and integrity tooling.

### Engineering operations

- **[orders](https://github.com/vantacorehq/orders)** — engineering intake and project-scoping workflow.

## Languages

Rust · C · C++ · Zig · Haskell · Python · x86-64 Assembly

## Engineering principles

Correctness is tested at boundaries, under contention, and across failure paths. Performance work is measured with explicit workloads and reproducible methodology. Design claims are tied to implementation and verification.

![Engineering activity](assets/engineering-stats.svg)

## Engineering inquiries

For scoped engineering work, use the **[engineering intake](https://github.com/vantacorehq/orders)** or contact **[Telegram](https://t.me/vantacode_rs)**.

A useful brief defines expected behavior, target environment, constraints, acceptance criteria, and deadline. Never submit credentials, private keys, seed phrases, or production secrets in public issues.

## Security

For vulnerability reports and responsible disclosure, see [SECURITY.md](SECURITY.md).

## Elsewhere

[All repositories](https://github.com/vantacorehq?tab=repositories) · [X](https://x.com/vantacorehq)
