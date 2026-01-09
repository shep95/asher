<![CDATA[<div align="center">

# 🚀 ASHER'S MEME COIN SNIPER BOT

### Automated Solana Trading with AI-Powered Analysis

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Solana](https://img.shields.io/badge/Solana-Mainnet-purple.svg)](https://solana.com)
[![Claude AI](https://img.shields.io/badge/AI-Claude%20Opus-orange.svg)](https://anthropic.com)
[![Railway](https://img.shields.io/badge/Deploy-Railway-0B0D0E.svg)](https://railway.app)

<img src="https://img.shields.io/badge/Trading-24%2F7-brightgreen" alt="24/7 Trading"/>
<img src="https://img.shields.io/badge/DEX-Jupiter-E8AC00" alt="Jupiter DEX"/>
<img src="https://img.shields.io/badge/Monitor-Axiom-00D4AA" alt="Axiom"/>

---

**Smart • Fast • Safe**

*Snipe trending meme coins with AI vision analysis and anti-rug protection*

[Quick Start](#-quick-start) • [Features](#-features) • [Setup Tonight](#-run-tonight) • [How It Works](#-how-it-works)

</div>

---

## ⚡ Quick Start

```bash
# 1. Clone & enter
cd solana_sniper_bot

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure (see setup guide below)
cp .env.example .env
nano .env  # Add your keys

# 4. Run the bot
python bot.py
```

---

## 🧠 Features

### 🎯 Three-Brain AI System
Our custom Claude Opus integration uses a sophisticated three-brain architecture:

| Brain | Function | What It Does |
|-------|----------|--------------|
| **Brain 1** | Core Logic | Pattern recognition, strategic thinking, first principles |
| **Brain 2** | Market Reading | Trapped traders, expectations vs reality, speed analysis |
| **Brain 3** | EMA Strategy | 200 EMA trend filter, 50 EMA momentum, 2R minimum |

### 📊 Technical Analysis
- **EMA 50/200** crossover signals
- **Golden Cross** detection (bullish)
- **Death Cross** detection (bearish)
- Trend strength & volatility metrics

### 🛡️ Anti-Rug Protection
Built-in filters to avoid scams:

| Filter | Setting | Why |
|--------|---------|-----|
| Min Liquidity | $8,000 | Ensures you can exit |
| Min Volume | $5,000 | Proves real trading |
| Market Cap | $10K - $10M | Sweet spot for gains |
| Min Transactions | 80 | Filters out dead coins |
| Protocol Whitelist | pump, moonshot, bonk | Only trusted platforms |

### 💰 Smart Capital Management
- **Max $150 per trade** - Never overexpose
- **50% capital allocation** - Balanced approach
- **2R minimum** - Risk:Reward validation
- **Daily loss limit** - Automatic protection

### 🔄 24/7 Operation
- Railway deployment ready
- Auto-restart on errors
- Health check endpoints
- Real-time status monitoring

---

## 🎮 Run Tonight

### What You Need

| Item | Where to Get It | Time |
|------|-----------------|------|
| 💳 Solana Wallet | [Phantom](https://phantom.app) | 2 min |
| 🪙 SOL (for trading) | [Coinbase](https://coinbase.com) / [Binance](https://binance.com) | 5 min |
| 🤖 Claude API Key | [Anthropic Console](https://console.anthropic.com) | 2 min |
| 📊 Axiom Account | [Axiom.trade](https://axiom.trade) | 2 min |

### Step-by-Step Setup

#### Step 1: Get a Wallet (2 minutes)

1. Install **Phantom** browser extension: [phantom.app](https://phantom.app)
2. Create new wallet → **Save your seed phrase securely!**
3. Click `Settings > Security > Export Private Key`
4. Copy the private key (Base58 format)

#### Step 2: Fund Your Wallet (5-10 minutes)

**Option A: From Exchange (Coinbase, Binance, Kraken)**
1. Buy SOL on the exchange
2. Withdraw to your Phantom wallet address
3. Wait for confirmation (~1 minute)

**Option B: Buy in Phantom**
1. Click "Buy" in Phantom
2. Use card or Apple Pay
3. Instant!

**Recommended Starting Amount:** $50-100 worth of SOL

#### Step 3: Get API Keys (5 minutes)

**Claude API (for AI Vision):**
1. Go to [console.anthropic.com](https://console.anthropic.com)
2. Create account → Get API key
3. Add credits ($10 minimum)

**Axiom API (for Token Monitoring):**
1. Go to [axiom.trade](https://axiom.trade)
2. Create account → Settings → API
3. Generate API key

#### Step 4: Configure the Bot (2 minutes)

```bash
# Copy the example config
cp .env.example .env

# Edit with your keys
nano .env
```

Fill in these values:
```env
# Your wallet private key (from Phantom)
PRIVATE_KEY=your_private_key_here

# Claude API key
CLAUDE_API_KEY=sk-ant-xxxxxxxxxxxxx

# Axiom API key  
AXIOM_API_KEY=your_axiom_key

# Trading settings (defaults are good!)
MAX_TRADE_USD=150.00
CAPITAL_ALLOCATION_PERCENT=50
```

#### Step 5: Run! (30 seconds)

```bash
python bot.py
```

You should see:
```
════════════════════════════════════════════════════════════
🚀 STARTING ASHER'S MEME COIN SNIPER BOT
════════════════════════════════════════════════════════════
✅ Bot initialized successfully!
🔑 Wallet: YourWalletAddress...
💰 Balance: X.XX SOL
🔄 Starting 24/7 token monitoring...
```

---

## 📖 How It Works

### Trading Flow

```
┌─────────────────┐
│  Axiom Monitor  │ ← Scans trending meme coins (5min)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Anti-Rug Check │ ← Filters: liquidity, volume, mcap, txns
└────────┬────────┘
         │ (passes?)
         ▼
┌─────────────────┐
│ Technical (EMA) │ ← EMA 50/200 alignment check
└────────┬────────┘
         │ (aligned?)
         ▼
┌─────────────────┐
│ AI Brain Scan   │ ← Claude Opus analyzes chart
└────────┬────────┘
         │ (confident?)
         ▼
┌─────────────────┐
│ Execute Trade   │ ← Jupiter DEX swap
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Monitor & Exit  │ ← Profit target or stop loss
└─────────────────┘
```

### Example Trade

```
🔬 Analyzing: PEPE2.0
   Mint: 7xKX...abc

📊 Technical Signal:
   • Price: $0.00001234
   • EMA 50: $0.00001150
   • EMA 200: $0.00000980
   • Bullish: True

🧠 AI Analysis:
   • Recommendation: BUY
   • Conviction: HIGH
   • Confidence: 85%
   • Market Phase: expansion

✅ BUY SIGNAL CONFIRMED!
   Trade Amount: 0.5 SOL ($75.00)

🎉 Successfully bought PEPE2.0
   Entry: $0.00001234
   Target: $0.00001481 (+20%)
   Stop: $0.00001111 (-10%)
```

---

## 💵 Fee Structure

| Fee Type | Amount | Notes |
|----------|--------|-------|
| Network Fee | ~0.000015 SOL | Per transaction |
| Priority Fee | ~0.0001 SOL | For faster execution |
| Jupiter Fee | 0% | Jupiter has no platform fee |
| Slippage | 5% max | Configurable |

**Total per trade:** ~0.0002 SOL (~$0.03)

---

## ⚙️ Configuration

### Trading Parameters

| Setting | Default | Description |
|---------|---------|-------------|
| `MAX_TRADE_USD` | $150 | Maximum per trade |
| `CAPITAL_ALLOCATION_PERCENT` | 50% | Portion of balance per trade |
| `PROFIT_TARGET_PERCENT` | 20% | Take profit level |
| `STOP_LOSS_PERCENT` | 10% | Stop loss level |
| `MIN_AI_CONFIDENCE` | 70% | Minimum AI confidence to trade |
| `MIN_CONVICTION_LEVEL` | MEDIUM | Minimum conviction (LOW/MEDIUM/HIGH) |

### Anti-Rug Filters

| Setting | Default | Description |
|---------|---------|-------------|
| `MIN_LIQUIDITY` | $8,000 | Minimum pool liquidity |
| `MIN_VOLUME` | $5,000 | Minimum 24h volume |
| `MIN_MARKET_CAP` | $10,000 | Minimum market cap |
| `MAX_MARKET_CAP` | $10,000,000 | Maximum market cap |
| `MIN_TRANSACTIONS` | 80 | Minimum transaction count |

### Enabled Protocols (Trusted)
- ✅ Pump.fun (`pump`)
- ✅ Pump AMM (`pumpAmm`)
- ✅ Moonshot (`moonshot`, `moonshotApp`)
- ✅ Bonk (`bonk`)
- ✅ Bags (`bags`)

---

## 🚀 Deploy to Railway (24/7)

1. Push code to GitHub
2. Connect Railway to your repo
3. Add environment variables
4. Deploy!

See [RAILWAY_DEPLOYMENT.md](docs/RAILWAY_DEPLOYMENT.md) for detailed guide.

---

## 📁 Project Structure

```
solana_sniper_bot/
├── bot.py                 # Main bot orchestrator
├── config/
│   └── settings.py        # Configuration & trading rules
├── modules/
│   ├── ai_vision.py       # Claude Opus Three-Brain AI
│   ├── jupiter_swap.py    # DEX trading with fees
│   ├── token_monitor.py   # Axiom + anti-rug filters
│   ├── technical_analysis.py  # EMA 50/200
│   ├── trading_engine.py  # Position management
│   ├── solana_client.py   # Wallet interaction
│   ├── chart_generator.py # Chart visualization
│   └── logger.py          # Logging setup
├── docs/
│   └── RAILWAY_DEPLOYMENT.md
├── Dockerfile             # Railway/Docker deployment
├── railway.toml           # Railway config
└── requirements.txt       # Dependencies
```

---

## ⚠️ Important Notes

### Risk Warning
```
⚠️ TRADING MEME COINS IS EXTREMELY RISKY
- Most meme coins go to zero
- Only trade what you can afford to lose
- This bot reduces risk but doesn't eliminate it
- Past performance doesn't guarantee future results
```

### Security
- **NEVER share your private key**
- Use a dedicated trading wallet
- Start with small amounts
- Monitor the bot regularly

### Not Financial Advice
This bot is for educational purposes. Always do your own research.

---

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| "Insufficient balance" | Add more SOL to wallet |
| "Quote failed" | Token may be illiquid, bot will skip |
| "AI confidence too low" | Normal, bot is being cautious |
| "Rate limited" | Wait a few minutes, uses backoff |
| Bot not finding tokens | Check Axiom API key, filters may be strict |

---

## 📞 Support

- Check [docs/](docs/) for detailed guides
- Review logs in `logs/` directory
- Adjust settings based on market conditions

---

<div align="center">

**Built for Asher • Powered by AI • Protected by Logic**

🌟 *Trade Smart, Trade Safe* 🌟

</div>
]]>