# 🚀 Solana Memecoin Sniper Bot - Complete Setup Guide

Welcome! You now have a production-ready automated trading bot for Solana meme coins.

## 📍 What You Have

A complete Python bot with:
- ✅ **AI Vision** (Claude): Sees chart patterns like a human trader
- ✅ **Technical Analysis**: EMA 50 & EMA 200 indicators  
- ✅ **Automated Trading**: Buy/sell execution on Jupiter DEX
- ✅ **Risk Management**: Stop losses, profit targets, position tracking
- ✅ **Token Monitoring**: Real-time new token detection via Axiom
- ✅ **Complete Logging**: Track every trade and decision

## 🎯 Quick Setup (5 minutes)

```bash
cd solana_sniper_bot

# 1. Install
pip install -r requirements.txt

# 2. Configure  
cp .env.example .env
# Edit .env - add your API keys

# 3. Test
python test_setup.py

# 4. Run
python bot.py

# 5. Monitor (in another terminal)
python dashboard.py
```

## 📁 Project Structure

```
solana_sniper_bot/
├── bot.py              ← MAIN BOT (run this!)
├── test_setup.py       ← Verify configuration
├── dashboard.py        ← Real-time monitoring
├── examples.py         ← Learn components
├── modules/            ← Core functionality
├── config/             ← Settings
└── README.md           ← Full documentation
```

## 🔑 What You Need

1. **Solana Private Key** (base58 format)
2. **Axiom API Key** (from axiom.co)
3. **Claude API Key** (from anthropic.com)
4. **SOL Balance** (0.5+ SOL for trading)

## 💡 How It Works

```
Every 30 seconds:
1. Check Axiom for new tokens
2. Analyze with EMA 50 & 200
3. Generate chart image
4. Claude AI analyzes visually
5. If both signals agree → BUY
6. Track position with targets/stops
7. Auto-sell at profit target or stop loss
```

## 📚 Documentation

- **README.md** - Full documentation
- **QUICKSTART.md** - 5-minute setup
- **ARCHITECTURE.md** - Technical details
- **SETUP_COMPLETE.md** - Complete guide

## 🛠️ Common Commands

```bash
# Setup
pip install -r requirements.txt
cp .env.example .env

# Test
python test_setup.py

# Run
python bot.py

# Monitor
python dashboard.py

# Learn
python examples.py

# Logs
tail -f logs/sniper_bot_*.log
```

## 🎓 Next Steps

1. Read [solana_sniper_bot/QUICKSTART.md](solana_sniper_bot/QUICKSTART.md)
2. Run `python test_setup.py` to verify setup
3. Try `python examples.py` to learn components
4. Start bot with `python bot.py`
5. Monitor with `python dashboard.py`

## ⚠️ Important

- Start with small amounts (0.01-0.1 SOL)
- Keep `.env` file private
- Monitor logs regularly  
- Adjust settings based on results
- Understand the code before running with real money

## 🆘 Troubleshooting

```bash
# Check setup
python test_setup.py

# View logs
tail -f logs/sniper_bot_*.log

# Test components
python examples.py

# See detailed docs
cat solana_sniper_bot/README.md
```

---

**You're ready to go! 🚀**

Start with: `python solana_sniper_bot/test_setup.py`
