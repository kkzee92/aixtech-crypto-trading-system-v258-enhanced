# Trading Strategies by Asset Class (v258 Enhanced)

Strategies consume normalized snapshots including multi-horizon indicators (EMA, Supertrend, ADX, Ichimoku, CCI, Williams %R, MFI, CMF, Aroon, Keltner), momentum (RSI, StochRSI, MACD, SMI, TSI, Stochastic), volume (OBV, Force Index, VWAP, BB, CVD, OFI, volume profile), anomaly, and regime flags. They produce structured signals with adaptive confluence.

## Bitcoin (BTC)

Conservative multi-horizon trend with high ADX/Ichimoku/Stochastic/OFI/Keltner preference, volume POC proximity, and wider ATR-based risk. Regime-adaptive sizing.

## Ethereum (ETH)

Trend + funding rate + ETH/BTC relative strength + OFI/CVD/Keltner filters.

## Major Altcoins

Momentum ranking with liquidity, volume, relative strength, OFI, and Keltner filters.

## Mid/Small Caps

High-volatility breakouts with strict liquidity, higher anomaly sensitivity, and Keltner breakout awareness.

## Stablecoins

Peg deviation and yield monitoring (informational).

## DeFi Tokens

Technical confluence + TVL/on-chain proxies + OFI/Keltner; smaller size due to smart-contract risk.

All signals must pass the deterministic RiskGate before any paper action.
