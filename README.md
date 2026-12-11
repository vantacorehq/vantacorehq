# VantaCore

**Systems engineering · runtime infrastructure · observability · GPU tooling**

I build software where correctness, resource behavior, and operational constraints matter. The portfolio spans storage engines, concurrent data structures, network analysis, low-level tooling, financial systems, and GPU memory models.

**Languages:** Rust, C++, Python, C, x86-64 Assembly, Zig.

**Engineering focus:** concurrency, memory and resource management, durability and recovery, deterministic behavior, observability, and measured performance.

## Engineering work

### Systems, memory & storage

- **[epoch-map](https://github.com/vantacorehq/epoch-map)** — fixed-capacity concurrent hash map with epoch-based reclamation and `no_std` support.
- **[NEXUS-WAL](https://github.com/vantacorehq/nexus-wal)** — write-ahead log with recovery, checksums, and crash-consistency testing.
- **[pageclock](https://github.com/vantacorehq/pageclock)** — clock-sweep buffer pool for fixed-size pages, with pinning and dirty-page tracking.
- **[vanta-alloc](https://github.com/vantacorehq/vanta-alloc)** — virtual-memory-backed bump allocator with an atomic allocation cursor.
- **[zig-ringbuf](https://github.com/vantacorehq/zig-ringbuf)** — bounded SPSC ring buffer and caller-backed arena in Zig.
- **[zwrap](https://github.com/vantacorehq/zwrap)** — native Rust DEFLATE implementation supporting raw, zlib, and gzip formats.

### Runtime, compute & low-level execution

- **[Warpforge](https://github.com/vantacorehq/warpforge)** — CUDA/C++ analysis of global-memory sectors, shared-memory bank conflicts, warp divergence, and GPU kernel behavior.
- **[CLOB](https://github.com/vantacorehq/clob)** — C++ limit-order-book engine with price-time priority and integer ticks.
- **[vanta-sift](https://github.com/vantacorehq/vanta-sift)** — byte and text search using x86-64 assembly with a C interface.

### Observability, security & verification

- **[Traceveil](https://github.com/vantacorehq/traceveil)** — streaming network-flow reconstruction, session analytics, anomaly detection, and interactive communication graphs.
- **[NetScope](https://github.com/vantacorehq/netscope)** — Linux TCP/UDP observability using eBPF, a terminal UI, and Prometheus metrics.
- **[RedactProxy](https://github.com/vantacorehq/RedactProxy)** — privacy proxy for masking sensitive data in LLM API traffic, including streamed responses.
- **[ANCHOR](https://github.com/vantacorehq/anchor)** — file-integrity baselines, parallel hashing, and change reports.
- **[ChangeProof](https://github.com/vantacorehq/ChangeProof)** — change verification through Git snapshots, regression checks, and evidence reports.

### Data systems & optimization

- **[Folio](https://github.com/vantacorehq/folio)** — append-only double-entry journal with balanced-entry validation and recovery.
- **[GRIDLOCK](https://github.com/vantacorehq/gridlock)** — queued RTGS settlement with liquidity constraints and exact batch optimization.
- **[NIHIL](https://github.com/vantacorehq/NIHIL)** — finite-domain constraint solver with propagation and branch-and-bound optimization.

## Engineering standards

- Define invariants and failure behavior before optimizing.
- Keep resource use, concurrency, and ownership explicit.
- Test boundaries, recovery paths, and regression-prone behavior.
- Treat benchmark output as measured evidence, not a performance claim.

## Work inquiries

For scoped engineering work, use the **[VantaCore engineering intake](https://github.com/vantacorehq/orders)** or contact **[Telegram: @vantacode_rs](https://t.me/vantacode_rs)**. A useful brief describes the expected behavior, target environment, constraints, acceptance criteria, and deadline.

Do not include credentials, private keys, seed phrases, or production secrets in public submissions.

## Security

For vulnerability reports and responsible disclosure, see [SECURITY.md](SECURITY.md).

## Links

- [All repositories](https://github.com/vantacorehq?tab=repositories)
- [Telegram: @vantacode_rs](https://t.me/vantacode_rs)
- [VantaCore on X](https://x.com/vantacorehq)
