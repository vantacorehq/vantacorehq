<div align="center">

# VantaCore

**Engineering systems that make complex work reliable.**

Systems · Infrastructure · Security · Financial Engineering

[GitHub](https://github.com/vantacorehq?tab=repositories) · [X: @vantacorehq](https://x.com/vantacorehq)

[![Profile CI](https://github.com/vantacorehq/vantacorehq/actions/workflows/ci.yml/badge.svg)](https://github.com/vantacorehq/vantacorehq/actions/workflows/ci.yml)

</div>

---

VantaCore is an independent engineering workspace focused on systems software, infrastructure tooling, security, reliability engineering, and deterministic financial technology. Projects are built around explicit behavior, testable invariants, and implementation detail—not presentation demos.

![Engineering activity](assets/engineering-stats.svg)

## Selected engineering work

### Systems, runtimes & performance

**[SINGULARITY](https://github.com/vantacorehq/singularity)** · Native x86-64 JIT compiler with validated IR, optimization passes, register allocation, and executable-memory management.

**[vanta-sift](https://github.com/vantacorehq/vanta-sift)** · Byte-search engine combining GNU Assembly, SIMD scanning, and a bounded-memory streaming CLI.

**[warpforge](https://github.com/vantacorehq/warpforge)** · CUDA memory-access analysis, warp-divergence modeling, and executable GPU benchmarks.

**[zig-ringbuf](https://github.com/vantacorehq/zig-ringbuf)** · Bounded SPSC ring buffer and caller-backed arena in Zig.

### Storage, memory & concurrency

**[nexus-wal](https://github.com/vantacorehq/nexus-wal)** · Checksummed write-ahead log, group commit, and deterministic crash recovery.

**[epoch-map](https://github.com/vantacorehq/epoch-map)** · Fixed-capacity concurrent hash map with explicit reader pinning and reclamation.

**[pageclock](https://github.com/vantacorehq/pageclock)** · Clock-sweep buffer pool with pin tracking, dirty-page writeback, and checksums.

**[vanta-alloc](https://github.com/vantacorehq/vanta-alloc)** · Rust bump allocator backed by native virtual memory.

**[zwrap](https://github.com/vantacorehq/zwrap)** · Dependency-free DEFLATE, zlib, and gzip implementation with bounded decoding and fuzz targets.

### Infrastructure, networking & security

**[netscope](https://github.com/vantacorehq/netscope)** · Linux network observability with eBPF, process attribution, terminal dashboards, and Prometheus metrics.

**[Vanta Sentinel](https://github.com/vantacorehq/vanta-sentinel)** · Rust source-to-runtime evidence pipeline with policy parsing, integrity-checked snapshots, source scanning, process supervision, and incident inspection.

**[Traceveil](https://github.com/vantacorehq/traceveil)** · Streaming network-flow reconstruction, anomaly detection, graph analytics, and session insights.

**[AFTERIMAGE](https://github.com/vantacorehq/afterimage)** · Incident reconstruction from heterogeneous logs with causal links, service graphs, and anomaly analysis.

**[RedactProxy](https://github.com/vantacorehq/RedactProxy)** · Policy-driven PII and secret filtering for OpenAI-compatible and Anthropic API traffic.

**[anchor](https://github.com/vantacorehq/anchor)** · Filesystem integrity monitoring with versioned SHA-256 baselines and drift detection.

**[ChangeProof](https://github.com/vantacorehq/ChangeProof)** · Comparative evidence that changed tests detect implementation changes.

### Verification, reliability & experimentation

**[STATEFORGE](https://github.com/vantacorehq/stateforge)** · Explicit-state model checker with invariant, deadlock, and counterexample analysis.

**[CHAOS FACTORY](https://github.com/vantacorehq/chaos-factory)** · Multi-language resilience laboratory for controlled workload degradation and failure experiments.

**[NIHIL](https://github.com/vantacorehq/NIHIL)** · Finite-domain constraint solver with propagation, bounded search, and linear optimization.

### Financial & data systems

**[COSTGRAPH](https://github.com/vantacorehq/costgraph)** · Deterministic cost attribution with exact integer allocation, reconciliation, and execution-fee ingestion.

**[CLOB](https://github.com/vantacorehq/clob)** · C++ limit-order-book engine with price-time priority, integer ticks, and explicit execution reports.

**[Folio](https://github.com/vantacorehq/folio)** · Append-only double-entry journal with balanced-entry validation and indexed statements.

**[GRIDLOCK](https://github.com/vantacorehq/gridlock)** · Queued payment-clearing engine with liquidity constraints and deterministic batch optimization.

### Workflow automation

**[MIMIC](https://github.com/vantacorehq/Mimic)** · Workflow runtime with dependency validation, simulation, approval gates, recovery controls, and a hash-chained audit trail.

**[orders](https://github.com/vantacorehq/orders)** · Structured engineering intake with validation and reproducible request briefs.

## Engineering inquiries & Commercial Licensing & Releases

The following flagship projects use AGPL-3.0-only, with commercial licensing available under separate written agreements.

| Product | Releases | Commercial licensing |
|---|---|---|
| [RedactProxy](https://github.com/vantacorehq/RedactProxy) | [GitHub Releases](https://github.com/vantacorehq/RedactProxy/releases) | [COMMERCIAL.md](https://github.com/vantacorehq/RedactProxy/blob/main/COMMERCIAL.md) |
| [CLOB](https://github.com/vantacorehq/clob) | [GitHub Releases](https://github.com/vantacorehq/clob/releases) | [COMMERCIAL.md](https://github.com/vantacorehq/clob/blob/main/COMMERCIAL.md) |
| [vanta-sift](https://github.com/vantacorehq/vanta-sift) | [GitHub Releases](https://github.com/vantacorehq/vanta-sift/releases) | [COMMERCIAL.md](https://github.com/vantacorehq/vanta-sift/blob/main/COMMERCIAL.md) |
| [NetScope](https://github.com/vantacorehq/netscope) | [GitHub Releases](https://github.com/vantacorehq/netscope/releases) | [COMMERCIAL.md](https://github.com/vantacorehq/netscope/blob/main/COMMERCIAL.md) |

Release workflows are configured to publish versioned assets and SHA-256 checksums when a `v*` tag is pushed. Platform support is product-specific and documented in each release. No v1.0.0 release is claimed until its tag-triggered workflow completes.

Technical & contract enquiries: [aab808603@gmail.com](mailto:aab808603@gmail.com).

## Engineering principles

- **Correctness:** boundaries, invariants, contention, and failure paths are tested.
- **Determinism:** state transitions and data representations stay explicit.
- **Performance:** optimization is tied to reproducible workloads.
- **Maintainability:** implementation, tests, and operational documentation ship together.

## Technology

Rust · C · C++ · Zig · Python · Haskell · Java · x86-64 Assembly

## Contact

**Technical & contract enquiries:** [aab808603@gmail.com](mailto:aab808603@gmail.com)  
**X:** [@vantacorehq](https://x.com/vantacorehq)

Security reports and responsible disclosure: [SECURITY.md](SECURITY.md).

---

<div align="center">
<sub>VantaCore · Independent software engineering</sub>
</div>
