#!/usr/bin/env python3
"""
Solana Memecoin Sniper Bot - File Index & Quick Reference
"""

PROJECT_STRUCTURE = """
📦 solana_sniper_bot/
│
├── 🚀 MAIN ENTRY POINTS
│   ├── bot.py                    Main bot (run this)
│   ├── __main__.py              Alternative entry point
│   └── dashboard.py             Real-time monitoring
│
├── 🧪 TESTING & SETUP
│   ├── test_setup.py            Verify configuration
│   └── examples.py              Learn the components
│
├── 📚 DOCUMENTATION
│   ├── README.md                Full documentation
│   ├── QUICKSTART.md            5-minute setup guide
│   ├── ARCHITECTURE.md          Technical details
│   ├── ADVANCED_CONFIG.md       Customization options
│   └── SETUP_COMPLETE.md        This setup summary
│
├── ⚙️  CONFIGURATION
│   ├── .env.example             Template (copy to .env)
│   ├── .env                     Your config (create this)
│   ├── config/
│   │   └── settings.py          Settings management
│   └── requirements.txt         Dependencies
│
├── 🧬 CORE MODULES (modules/)
│   ├── logger.py                📝 Logging setup
│   ├── solana_client.py         💰 Wallet & RPC
│   ├── jupiter_swap.py          🔄 DEX swaps
│   ├── token_monitor.py         👀 Token monitoring
│   ├── technical_analysis.py    📈 EMA indicators
│   ├── ai_vision.py             🤖 Claude analysis
│   ├── chart_generator.py       📊 Chart creation
│   └── trading_engine.py        💸 Trade execution
│
├── 📁 DATA
│   └── logs/                    Trading logs
│
└── 🔐 SECURITY
    └── .gitignore              Don't commit secrets
"""

QUICK_REFERENCE = """
╔════════════════════════════════════════════════════════════════╗
║        SOLANA MEMECOIN SNIPER BOT - QUICK REFERENCE            ║
╚════════════════════════════════════════════════════════════════╝

📋 FILE DESCRIPTIONS
────────────────────────────────────────────────────────────────

MAIN EXECUTABLE
  bot.py (700+ lines)
    - Main bot orchestration
    - Monitoring loop
    - Analysis & trading decision pipeline
    - Run with: python bot.py

UTILITIES
  test_setup.py
    - Verify all API connections
    - Check configuration
    - Run before starting: python test_setup.py

  dashboard.py
    - Real-time monitoring
    - View wallet & positions
    - Run in second terminal: python dashboard.py

  examples.py
    - Learn how to use components
    - Test each module separately
    - Run with: python examples.py

MODULES (in modules/ directory)
────────────────────────────────────────────────────────────────

  logger.py (30 lines)
    - Centralized logging setup
    - File + console handlers
    - Used by all modules

  solana_client.py (65 lines)
    - Wallet initialization
    - Balance checking
    - RPC client wrapper
    - Transaction signing

  jupiter_swap.py (90 lines)
    - Quote fetching
    - Swap instruction generation
    - Token price queries
    - Jupiter DEX API integration

  token_monitor.py (110 lines)
    - Axiom API integration
    - New token detection
    - Chart data fetching
    - Position tracking

  technical_analysis.py (100 lines)
    - EMA 50 & 200 calculation
    - Golden/Death cross detection
    - Trend strength analysis
    - Volatility calculation

  ai_vision.py (130 lines)
    - Claude integration
    - Chart image analysis
    - AI personality/brain
    - Trading recommendations

  chart_generator.py (90 lines)
    - matplotlib charts
    - Price + EMA visualization
    - PNG image generation

  trading_engine.py (130 lines)
    - Position management
    - Buy/sell execution
    - Profit target tracking
    - Stop loss monitoring

CONFIG
  config/settings.py
    - Environment variable loading
    - Settings validation
    - Configuration access

  .env.example
    - Template for configuration
    - All available settings
    - Copy to .env and fill in

DOCUMENTATION
────────────────────────────────────────────────────────────────

  README.md
    - Full project documentation
    - Features & setup
    - Architecture overview
    - API requirements

  QUICKSTART.md
    - 5-minute setup guide
    - Configuration tips
    - Troubleshooting
    - Quick reference

  ARCHITECTURE.md
    - Component architecture
    - Data flow diagrams
    - API integration points
    - Extension points

  ADVANCED_CONFIG.md
    - Advanced settings
    - Customization options
    - Risk parameters
    - Optional features

═════════════════════════════════════════════════════════════════
"""

COMMAND_REFERENCE = """
╔════════════════════════════════════════════════════════════════╗
║                  COMMAND QUICK REFERENCE                       ║
╚════════════════════════════════════════════════════════════════╝

SETUP
  pip install -r requirements.txt
  cp .env.example .env
  # Edit .env with your API keys

VERIFY SETUP
  python test_setup.py

RUN BOT
  python bot.py
  # Or: python -m solana_sniper_bot

MONITOR
  python dashboard.py

LEARN
  python examples.py

LOGS
  tail -f logs/sniper_bot_*.log
  tail -f logs/sniper_bot_YYYYMMDD.log  # Specific date

═════════════════════════════════════════════════════════════════
"""

TRADING_FLOW = """
╔════════════════════════════════════════════════════════════════╗
║              TRADING DECISION FLOW                              ║
╚════════════════════════════════════════════════════════════════╝

1. MONITOR (token_monitor.py)
   └─ Check Axiom for new tokens every 30s

2. ANALYZE (technical_analysis.py + ai_vision.py)
   ├─ Get price history (200+ candles)
   ├─ Calculate EMA 50 & EMA 200
   ├─ Generate chart image
   └─ Claude AI analyzes chart

3. SIGNAL (analysis results)
   ├─ EMA 50 > EMA 200? (bullish)
   ├─ Golden cross detected? (buy signal)
   ├─ AI recommends BUY? (confidence > 60%)
   └─ → BUY if all signals align

4. EXECUTE (trading_engine.py + jupiter_swap.py)
   ├─ Get Jupiter quote
   ├─ Get swap instructions
   ├─ Sign + send transaction
   └─ Store position data

5. MONITOR (trading_engine.py)
   ├─ Track open positions
   ├─ Check profit targets (auto-sell at +50%)
   ├─ Check stop losses (auto-sell at -10%)
   ├─ Check sell signals
   └─ → SELL when condition met

6. LOG (logger.py)
   ├─ All trades (buy/sell)
   ├─ Profit/loss
   ├─ Errors & warnings
   └─ timestamps & details

═════════════════════════════════════════════════════════════════
"""

CONFIGURATION_QUICK_START = """
╔════════════════════════════════════════════════════════════════╗
║             CONFIGURATION QUICK START                          ║
╚════════════════════════════════════════════════════════════════╝

MINIMAL (.env)
──────────────
PRIVATE_KEY=your_base58_key
AXIOM_API_KEY=your_axiom_key
CLAUDE_API_KEY=your_claude_key
SOLANA_RPC_URL=https://api.mainnet-beta.solana.com

CONSERVATIVE (Low Risk)
──────────────────────
MAX_BUY_AMOUNT_SOL=0.01
PROFIT_TARGET_PERCENT=25
STOP_LOSS_PERCENT=5
MIN_LIQUIDITY_USD=5000

AGGRESSIVE (High Risk)
──────────────────────
MAX_BUY_AMOUNT_SOL=0.5
PROFIT_TARGET_PERCENT=100
STOP_LOSS_PERCENT=20
MIN_LIQUIDITY_USD=500

BALANCED (Default)
──────────────────
MAX_BUY_AMOUNT_SOL=0.1
PROFIT_TARGET_PERCENT=50
STOP_LOSS_PERCENT=10
MIN_LIQUIDITY_USD=1000

═════════════════════════════════════════════════════════════════
"""

KEY_METRICS = """
╔════════════════════════════════════════════════════════════════╗
║              KEY PERFORMANCE METRICS                           ║
╚════════════════════════════════════════════════════════════════╝

TECHNICAL INDICATORS
  • EMA 50: Short-term trend (reacts fast)
  • EMA 200: Long-term trend (stable baseline)
  • Golden Cross: EMA 50 > EMA 200 (BUY signal)
  • Death Cross: EMA 50 < EMA 200 (SELL signal)

AI ANALYSIS
  • Confidence: 0-100% (higher = more conviction)
  • Patterns: Wedges, pennants, cups, etc.
  • Volume: Increasing on breakout (bullish)
  • Risk Level: LOW/MEDIUM/HIGH

TRADING METRICS
  • Win Rate: % of profitable trades
  • Avg Gain: Average profit per win
  • Avg Loss: Average loss per stop
  • Profit Factor: Total gains / total losses
  • Sharpe Ratio: Risk-adjusted returns

POSITION MANAGEMENT
  • Entry Price: Buy price
  • Profit Target: Sell at +X%
  • Stop Loss: Sell at -Y%
  • Exit Price: Actual sell price
  • P&L %: Profit/loss percentage

═════════════════════════════════════════════════════════════════
"""

if __name__ == "__main__":
    print(PROJECT_STRUCTURE)
    print("\n")
    print(QUICK_REFERENCE)
    print("\n")
    print(COMMAND_REFERENCE)
    print("\n")
    print(TRADING_FLOW)
    print("\n")
    print(CONFIGURATION_QUICK_START)
    print("\n")
    print(KEY_METRICS)
    
    print("\n" + "="*70)
    print("For detailed information, see:")
    print("  - README.md        (full docs)")
    print("  - QUICKSTART.md    (5-min setup)")
    print("  - ARCHITECTURE.md  (technical)")
    print("  - SETUP_COMPLETE.md (complete guide)")
    print("="*70)
