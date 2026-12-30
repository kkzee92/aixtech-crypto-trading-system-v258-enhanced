"""Immutable audit logger with HMAC-style chaining (v258)."""

import hashlib
import json
from datetime import datetime, timezone
from typing import Any, Dict


class AuditLogger:
    """Append-only audit with hash chaining for integrity."""

    def __init__(self):
        self.last_hash = "0" * 64

    def log_event(self, event_type: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        timestamp = datetime.now(timezone.utc).isoformat()
        entry = {
            "timestamp": timestamp,
            "event_type": event_type,
            "payload": payload,
            "prev_hash": self.last_hash,
            "version": "v258",
        }
        content = json.dumps(entry, sort_keys=True).encode()
        entry_hash = hashlib.sha256(content).hexdigest()
        entry["hash"] = entry_hash
        self.last_hash = entry_hash
        # In production, persist to append-only store with correlation IDs
        return entry
