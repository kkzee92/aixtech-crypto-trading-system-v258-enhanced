"""DeFi narrative / on-chain proxy strategy (v258)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class DeFiNarrativeStrategy(BaseStrategy):
    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        tvl = market_snapshot.get("tvl_change", 0)
        return {
            "action": "hold",
            "confidence": 0.0,
            "size_hint": 0.0,
            "rationale": "DeFi module with TVL/on-chain and OFI awareness.",
            "metadata": {"tvl_change": tvl, "version": "v258"},
        }
