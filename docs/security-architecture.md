# Zero-Trust Cyber & Data Security Architecture (v258)

## Core Principles

- **Never trust, always verify**: All inputs (market data, agent outputs, user configs) are validated.
- **Least privilege**: API keys (if any) are trade-only, never withdraw. Agents receive redacted snapshots only.
- **Defense in depth**: Multiple independent gates (anomaly, risk, kill switches, Keltner/OFI filters).
- **Immutable audit**: HMAC-chained logs with correlation IDs for forensics.
- **AI-agent harness**: Isolation, redaction, structured validation, and context minimization (building on zeekiankok92 patterns).

## Components

- `ContextRedactor`: Strips API keys, secrets, AWS keys, wallet addresses, JWTs, Discord/Telegram tokens, and sensitive patterns (expanded in v258).
- `AuditLogger`: Append-only chaining with SHA-256 HMAC-style integrity and version metadata.
- `RiskGate`: Deterministic, non-bypassable checks including ADX, Stochastic, OFI, CVD, Keltner position, CCI, MFI, liquidity, anomaly.
- Rate-limit and circuit-breaker stubs on external feeds.
- Encryption-at-rest recommendations for state stores.

## Operational Checklist

- Rotate secrets regularly.
- Scan dependencies and secrets in CI.
- Test kill switches.
- Monitor anomaly scores, order-flow imbalances, and audit integrity.
- Use paper/testnet only.
