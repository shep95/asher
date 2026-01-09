# Project Architecture

## Overview

```
Solana Memecoin Sniper Bot
├── Monitoring Layer (Token Detection)
├── Analysis Layer (Technical + AI Vision)
├── Decision Layer (Signal Processing)
├── Execution Layer (Trade Management)
└── Logging Layer (All Events)
```

## Component Architecture

### 1. Token Monitoring (`modules/token_monitor.py`)
```
Axiom API Integration
    ↓
New Token Detection
    ├─ Filter by age
    ├─ Filter by liquidity
    └─ Fetch chart data (OHLCV)
```

### 2. Technical Analysis (`modules/technical_analysis.py`)
```
Price History
    ↓
EMA Calculation
    ├─ EMA 50 (short-term trend)
    └─ EMA 200 (long-term trend)
    ↓
Signal Generation
    ├─ Golden Cross (buy signal)
    ├─ Death Cross (sell signal)
    ├─ Trend Strength (RSI-like)
    └─ Volatility Analysis
```

### 3. Chart Generation (`modules/chart_generator.py`)
```
Price Data + EMAs
    ↓
matplotlib Chart
    ├─ Price line (white)
    ├─ EMA 50 (cyan)
    ├─ EMA 200 (orange)
    └─ Fill between (green/red)
    ↓
PNG Image (bytes)
```

### 4. AI Vision Analysis (`modules/ai_vision.py`)
```
Chart Image
    ↓
Claude 3.5 Sonnet
    ├─ System Prompt (personality)
    ├─ User Message (technical data)
    └─ Vision Analysis
    ↓
JSON Response
    ├─ Recommendation (BUY/SELL/HOLD)
    ├─ Confidence (0-100)
    ├─ Entry/Exit Points
    ├─ Risk Level
    └─ Chart Patterns Identified
```

### 5. Trading Engine (`modules/trading_engine.py`)
```
Buy Signal
    ├─ Get Jupiter quote
    ├─ Execute swap
    ├─ Store position
    │   ├─ Entry price
    │   ├─ Profit target
    │   └─ Stop loss
    └─ Track in memory

Sell Signal
    ├─ Calculate P&L
    ├─ Execute reverse swap
    ├─ Close position
    └─ Log results
```

### 6. Solana Client (`modules/solana_client.py`)
```
Private Key
    ↓
Solana RPC Client
    ├─ Get balance
    ├─ Get token info
    ├─ Send transactions
    └─ Confirm status
```

### 7. Jupiter Swap (`modules/jupiter_swap.py`)
```
Input/Output Tokens
    ↓
Get Quote (amount out)
    ↓
Get Swap Instructions
    ↓
Sign + Send
    ↓
Confirm on chain
```

## Data Flow

```
START
  │
  ├─→ Monitor Axiom (every 30s)
  │     └─→ New tokens?
  │
  ├─→ Fetch price history
  │     └─→ 200+ candles
  │
  ├─→ Technical Analysis (parallel)
  │     ├─→ EMA 50 & 200
  │     ├─→ Trend strength
  │     └─→ Volatility
  │
  ├─→ Generate Chart
  │     └─→ PNG with indicators
  │
  ├─→ AI Vision Analysis
  │     ├─→ Pattern detection
  │     ├─→ Volume analysis
  │     └─→ Signal generation
  │
  ├─→ Decision Logic
  │     ├─→ Technical signals ✓?
  │     └─→ AI confidence ✓?
  │         └─→ Both YES → BUY
  │
  ├─→ Execute Trade (if signals align)
  │     ├─→ Get Jupiter quote
  │     ├─→ Sign transaction
  │     └─→ Send + confirm
  │
  ├─→ Monitor Position
  │     ├─→ Price > profit target? → SELL
  │     ├─→ Price < stop loss? → SELL
  │     ├─→ Death cross? → SELL
  │     └─→ AI says sell? → SELL
  │
  └─→ Repeat
```

## State Management

```
Bot State
├─ price_history[mint] = [prices...]
├─ analyzed_tokens[mint] = {
│     "timestamp": datetime,
│     "signal": {...},
│     "ai_analysis": {...}
│   }
└─ trading_engine.positions[mint] = {
      "status": "open|closed",
      "entry_price": float,
      "profit_target": float,
      "stop_loss": float,
      "exit_price": float (if closed),
      "profit_loss_percent": float (if closed)
    }
```

## API Integration Points

```
┌─────────────────────────────────────────┐
│   External APIs                         │
├─────────────────────────────────────────┤
│                                         │
│  Axiom (Token Monitoring)               │
│  └─ GET /tokens/new                     │
│  └─ GET /tokens/{mint}/chart            │
│                                         │
│  Jupiter (Swaps)                        │
│  └─ GET /quote                          │
│  └─ POST /swap                          │
│                                         │
│  Solana RPC (Blockchain)                │
│  └─ getBalance()                        │
│  └─ sendTransaction()                   │
│                                         │
│  Claude (AI Vision)                     │
│  └─ POST /messages (with image)         │
│                                         │
└─────────────────────────────────────────┘
```

## Error Handling

```
Each module has:
├─ try/except blocks
├─ Logging at each step
├─ Graceful degradation
└─ Retry logic (where applicable)

Bot continues on:
├─ API timeouts
├─ Failed analyses
├─ Quote unavailable
└─ Transaction fails
```

## Performance Considerations

```
Parallel Operations:
├─ Multiple token analysis (async)
├─ Chart generation (CPU-bound)
└─ API calls (network-bound)

Caching:
├─ Price history (in memory)
├─ Analyzed tokens (prevent re-analysis)
└─ Chart images (temporary)

Async/Await:
├─ API calls (httpx)
├─ Jupiter quotes (async)
└─ Token monitoring (async loop)
```

## Security Flow

```
Private Key
    ↓ (base58 decode)
Account Object
    ↓ (never exposed)
Transaction Signing
    ↓ (local only)
Signed Transaction
    ↓ (to network)
Confirmation
```

## Logging Architecture

```
logger.py (centralized)
    │
    ├─→ File Handler
    │     └─→ logs/sniper_bot_YYYYMMDD.log
    │          ├─ DEBUG level
    │          └─ All details
    │
    └─→ Console Handler
          └─ Terminal
               ├─ INFO level
               └─ User-friendly
```

## Extension Points

The bot is designed to be extended:

```python
# Add new indicator
class TechnicalAnalyzer:
    @staticmethod
    def calculate_rsi(prices):
        # Add RSI calculation
        pass

# Add new AI model
class AIVisionAnalyzer:
    async def analyze_with_gpt4v(self):
        # Use GPT-4 Vision instead
        pass

# Add new DEX
class RaydiumSwap:
    async def get_quote(self):
        # Raydium integration
        pass

# Add notifications
class NotificationManager:
    async def send_telegram(self):
        # Send alerts
        pass
```

## Database (Optional)

Currently stores in-memory. To add persistence:

```python
# Add SQLAlchemy models
class Position(Base):
    id: int
    mint: str
    entry_price: float
    exit_price: float
    # ... more fields

# Store to DB
session.add(position)
session.commit()
```

---

This architecture is modular, async-first, and designed for easy extension and customization.
