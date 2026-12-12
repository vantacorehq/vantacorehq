# VantaCore

**Systems Engineering · Compilers · Runtimes · Infrastructure**

Building systems where correctness, performance, and explicit behavior matter.

## Areas of Engineering

- Compiler construction and native code generation
- Concurrency, memory management, and reclamation
- Storage engines, write-ahead logging, and crash recovery
- Model checking, state-space exploration, and invariant verification
- Networking, observability, and systems security
- Financial infrastructure and exact-state processing

## Selected Projects

- **[SINGULARITY](https://github.com/vantacorehq/singularity)** — native x86-64 JIT compiler with validated IR, optimization, register caching, and differential execution tests.
- **[STATEFORGE](https://github.com/vantacorehq/stateforge)** — explicit-state model checker with deterministic exploration, invariant checking, and replayable counterexamples.
- **[epoch-map](https://github.com/vantacorehq/epoch-map)** — concurrent hash map with epoch-based reclamation and `no_std` support.
- **[NEXUS-WAL](https://github.com/vantacorehq/nexus-wal)** — write-ahead logging engine with checksummed records, recovery, and crash-consistency tests.
- **[NetScope](https://github.com/vantacorehq/netscope)** — Linux network observability using eBPF, terminal dashboards, and Prometheus metrics.
- **[CLOB](https://github.com/vantacorehq/clob)** — C++ limit-order-book engine with price-time priority and integer tick accounting.
- **[Folio](https://github.com/vantacorehq/folio)** — append-only double-entry journal with balanced-entry validation and recovery.
- **[GRIDLOCK](https://github.com/vantacorehq/gridlock)** — queued RTGS settlement with liquidity constraints and exact batch optimization.

## Languages

Rust · C · C++ · Zig · Python · Haskell · x86-64 Assembly

## Engineering Philosophy

Correctness before cleverness. Explicit guarantees over vague promises. Tests as evidence, not decoration. Performance claims backed by reproducible measurements.

![Engineering activity](assets/engineering-stats.svg)

## Engineering Inquiries

For scoped engineering work, use the **[engineering intake](https://github.com/vantacorehq/orders)** or contact **[Telegram: @vantacode_rs](https://t.me/vantacode_rs)**.

A useful brief defines expected behavior, target environment, constraints, acceptance criteria, and deadline. Never submit credentials, private keys, seed phrases, or production secrets in public issues.

## Security

For vulnerability reports and responsible disclosure, see [SECURITY.md](SECURITY.md).

## Elsewhere

- [All repositories](https://github.com/vantacorehq?tab=repositories)
- [X](https://x.com/vantacorehq)
