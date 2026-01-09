# Quick Start Guide - Solana Memecoin Sniper Bot

## 🚀 5-Minute Setup

### Step 1: Clone and Install
```bash
cd solana_sniper_bot
pip install -r requirements.txt
```

### Step 2: Get API Keys
You'll need:
1. **Axiom API Key** - Sign up at https://axiom.co
2. **Claude API Key** - Get from https://console.anthropic.com
3. **Solana Private Key** - Export from your wallet (base58 format)

### Step 3: Configure
```bash
cp .env.example .env
nano .env  # Edit with your API keys and settings
```

Key settings:
```env
PRIVATE_KEY=your_base58_key_here
AXIOM_API_KEY=your_axiom_key
CLAUDE_API_KEY=your_claude_key
MAX_BUY_AMOUNT_SOL=0.1
PROFIT_TARGET_PERCENT=50
STOP_LOSS_PERCENT=10
```

### Step 4: Test Setup
```bash
python test_setup.py
```

Should show ✅ for wallet, API keys, and settings.

### Step 5: Run Bot
```bash
python bot.py
```

Open another terminal for the dashboard:
```bash
python dashboard.py
```

## 📊 How It Works in Real-Time

1. **Scan** - Checks Axiom for new token launches every 30 seconds
2. **Analyze** - Pulls price history and calculates EMAs
3. **Vision** - Claude AI analyzes the chart visually
4. **Decide** - Buys if EMA signals align with AI confidence
5. **Monitor** - Tracks positions and auto-sells at targets/stops

## 💡 Understanding the Signals

### Buy Signal ✅
- EMA 50 crosses above EMA 200 (Golden Cross)
- Trend is bullish (50 > 200)
- AI says BUY with high confidence

### Sell Signal ❌
- EMA 50 crosses below EMA 200 (Death Cross)
- Profit target reached (default +50%)
- Stop loss hit (default -10%)
- AI says SELL with high confidence

## 📈 Example Trade Flow

```
New Token Detected: MOON
├─ Price: $0.000001
├─ Fetch 200 candles
├─ Calculate EMAs
│  ├─ EMA 50: $0.0000009
│  └─ EMA 200: $0.0000008
├─ Generate chart
├─ Claude analyzes chart
│  ├─ Pattern: Bullish pennant
│  ├─ Volume: Increasing
│  ├─ Confidence: 85%
│  └─ Recommendation: BUY
├─ Check conditions
│  ├─ Bullish trend: ✅
│  ├─ Golden cross: ✅
│  ├─ AI confidence: ✅
│  └─ Buy: YES
├─ Execute: Buy 0.08 SOL worth
├─ Position tracking
│  ├─ Entry: $0.000001
│  ├─ Target: $0.0000015 (+50%)
│  └─ Stop: $0.0000009 (-10%)
└─ Monitor until target/stop hit
```

## ⚙️ Configuration Tips

### Conservative (Lower Risk)
```env
MAX_BUY_AMOUNT_SOL=0.01
PROFIT_TARGET_PERCENT=25
STOP_LOSS_PERCENT=5
MIN_LIQUIDITY_USD=5000
TOKEN_AGE_MIN_SECONDS=30
```

### Aggressive (Higher Reward)
```env
MAX_BUY_AMOUNT_SOL=0.5
PROFIT_TARGET_PERCENT=100
STOP_LOSS_PERCENT=15
MIN_LIQUIDITY_USD=500
TOKEN_AGE_MIN_SECONDS=0
```

### Balanced (Default)
```env
MAX_BUY_AMOUNT_SOL=0.1
PROFIT_TARGET_PERCENT=50
STOP_LOSS_PERCENT=10
MIN_LIQUIDITY_USD=1000
TOKEN_AGE_MIN_SECONDS=0
```

## 📝 Monitoring

### View Logs
```bash
tail -f logs/sniper_bot_*.log
```

### Check Positions
```bash
# See open positions
python -c "from bot import *; import asyncio; asyncio.run(main())"
```

### Review Trades
All trades logged in `logs/` with:
- Entry price and time
- AI analysis details
- Exit price, reason, and P&L
- Position tracking

## 🔒 Security Checklist

- ✅ Never commit `.env` to git
- ✅ Use a separate wallet for trading
- ✅ Start with small amounts
- ✅ Monitor bot regularly
- ✅ Keep private key secure
- ✅ Test on devnet first (optional)
- ✅ Use VPN for RPC calls (optional)

## 🛠️ Troubleshooting

### Bot won't start
```bash
python test_setup.py  # Check what's missing
```

### No API responses
- Check internet connection
- Verify API keys in `.env`
- Check API rate limits

### No trades executing
- Verify wallet has SOL balance
- Check `MIN_LIQUIDITY_USD` isn't too high
- Check logs for AI confidence levels
- Review token age filters

### High slippage on swaps
- Increase `SLIPPAGE_BPS` in code
- Trade larger amounts (better liquidity)
- Use faster RPC endpoint

## 📚 Learning Resources

- **Technical Analysis**: See `technical_analysis.py` for EMA logic
- **Trading**: See `trading_engine.py` for buy/sell mechanics
- **AI Vision**: See `ai_vision.py` for Claude integration
- **API Integration**: See `jupiter_swap.py` and `token_monitor.py`

## 🎯 Next Steps

1. Start with small amounts ($5-10 SOL)
2. Monitor bot for 24 hours
3. Adjust settings based on results
4. Increase position size gradually
5. Add more indicators if desired

## 📞 Support

For issues:
1. Check logs: `logs/sniper_bot_*.log`
2. Run test: `python test_setup.py`
3. Review examples: `python examples.py`
4. Check API status pages
5. Verify configuration

---

**Happy sniping! 🎯🚀**

Remember: Start small, monitor closely, and adjust as you learn what works for your strategy.
