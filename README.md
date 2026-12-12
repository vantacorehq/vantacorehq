# VantaCore

**Systems engineering · compilers · runtimes · storage · observability**

I build low-level software around explicit invariants: memory ownership, concurrency, execution semantics, durability, and measurable resource behavior.

**Run the compiler, don't just read about it:** [SINGULARITY terminal showcase](https://github.com/vantacorehq/singularity#run-the-terminal-showcase) builds native x86-64 code, executes it, and checks it against an independent reference implementation.

**Languages:** Rust · C · C++ · Zig · Python · x86-64 Assembly

![Engineering activity](assets/engineering-stats.svg)

## Selected engineering work

### Compilers & execution

- **[SINGULARITY](https://github.com/vantacorehq/singularity)** — native x86-64 JIT compiler with validated IR, optimization, W^X code generation, and differential testing.
- **[vanta-sift](https://github.com/vantacorehq/vanta-sift)** — byte and text search using x86-64 assembly behind a C interface.
- **[Warpforge](https://github.com/vantacorehq/warpforge)** — CUDA/C++ analysis of memory transactions, bank conflicts, warp divergence, and kernel behavior.

### Concurrency, memory & storage

- **[epoch-map](https://github.com/vantacorehq/epoch-map)** — fixed-capacity concurrent hash map with epoch-based reclamation and `no_std` support.
- **[NEXUS-WAL](https://github.com/vantacorehq/nexus-wal)** — write-ahead log with recovery, checksums, and crash-consistency testing.
- **[pageclock](https://github.com/vantacorehq/pageclock)** — clock-sweep buffer pool with pinning and dirty-page tracking.
- **[vanta-alloc](https://github.com/vantacorehq/vanta-alloc)** — virtual-memory-backed bump allocator with an atomic allocation cursor.
- **[zig-ringbuf](https://github.com/vantacorehq/zig-ringbuf)** — bounded SPSC ring buffer and caller-backed arena.
- **[zwrap](https://github.com/vantacorehq/zwrap)** — native Rust DEFLATE implementation for raw, zlib, and gzip streams.

### Networking, observability & security

- **[NetScope](https://github.com/vantacorehq/netscope)** — Linux TCP/UDP observability with eBPF, a terminal UI, and Prometheus metrics.
- **[Traceveil](https://github.com/vantacorehq/traceveil)** — streaming network-flow reconstruction, session analytics, anomaly detection, and communication graphs.
- **[RedactProxy](https://github.com/vantacorehq/RedactProxy)** — privacy proxy for masking sensitive data in LLM API traffic, including streamed responses.
- **[ANCHOR](https://github.com/vantacorehq/anchor)** — file-integrity baselines, parallel hashing, and change reports.
- **[ChangeProof](https://github.com/vantacorehq/ChangeProof)** — change verification through Git snapshots, regression checks, and evidence reports.

### Data systems & optimization

- **[CLOB](https://github.com/vantacorehq/clob)** — C++ limit-order-book engine with price-time priority and integer ticks.
- **[Folio](https://github.com/vantacorehq/folio)** — append-only double-entry journal with balanced-entry validation and recovery.
- **[GRIDLOCK](https://github.com/vantacorehq/gridlock)** — queued RTGS settlement with liquidity constraints and exact batch optimization.
- **[NIHIL](https://github.com/vantacorehq/NIHIL)** — finite-domain constraint solver with propagation and branch-and-bound optimization.

## Engineering approach

- Specify invariants, ownership, and failure behavior before optimization.
- Make concurrency and resource lifetimes explicit.
- Test boundaries, recovery paths, and adversarial inputs.
- Use differential tests and sanitizers where applicable.
- Treat benchmark output as evidence, not a marketing claim.

## Engineering inquiries

For scoped work, use the **[engineering intake](https://github.com/vantacorehq/orders)** or contact **[Telegram: @vantacode_rs](https://t.me/vantacode_rs)**.

A useful brief includes expected behavior, target environment, constraints, acceptance criteria, and deadline. Never submit credentials, private keys, seed phrases, or production secrets in public issues.

## Security

For vulnerability reports and responsible disclosure, see [SECURITY.md](SECURITY.md).

## Elsewhere

- [Repositories](https://github.com/vantacorehq?tab=repositories)
- [X](https://x.com/vantacorehq)
