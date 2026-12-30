# Architecture Overview (v258)

Paper-only information system with layered zero-trust design.

1. **Data Ingestion**: Multi-source (WebSocket preferred, REST fallback), anomaly pre-filter, CVD/OFI/Keltner proxies.
2. **Multi-Agent Analysis**: Specialists operate exclusively on redacted snapshots.
3. **Strategy Layer**: Per-asset-class modules with regime-adaptive multi-factor confluence.
4. **Risk Gate**: Deterministic, non-bypassable checks.
5. **Paper Execution**: Simulated only.
6. **Audit & Monitoring**: Immutable chained logs, kill switches.

Builds on AI-agent harness patterns from zeekiankok92 for isolation and structured outputs.
