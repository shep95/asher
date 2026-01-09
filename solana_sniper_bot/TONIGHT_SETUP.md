# 🌙 RUN THIS TONIGHT - Quick Setup Guide

**Time Required: ~10 minutes**

---

## ⚡ CHECKLIST

```
□ Step 1: Phantom Wallet (2 min)
□ Step 2: Get SOL (5 min)  
□ Step 3: Claude API Key (2 min)
□ Step 4: Configure & Run (1 min)
```

**NO Axiom needed!** Token data comes from DexScreener (FREE, no API key!)

---

## Step 1: Phantom Wallet 💳

### Download
- **Chrome/Brave**: [phantom.app](https://phantom.app)
- **iOS/Android**: Search "Phantom" in App Store

### Setup
1. Click "Create new wallet"
2. **WRITE DOWN YOUR SEED PHRASE** (12 words) on paper
3. Confirm seed phrase
4. Done!

### Get Private Key (needed for bot)
1. Click ⚙️ Settings (bottom right)
2. Click "Security & Privacy"
3. Click "Show Private Key"
4. Enter your password
5. **Copy the private key** (starts with a bunch of letters/numbers)

---

## Step 2: Get SOL 🪙

You need SOL to trade. **Start with $50-100.**

### Option A: Coinbase (easiest in US)
1. [coinbase.com](https://coinbase.com) - sign up
2. Buy SOL with card/bank
3. Send → Your Phantom wallet address
   - Find your address: Phantom → Click your wallet name at top → Copy

### Option B: Binance (most options)
1. [binance.com](https://binance.com) - sign up  
2. Buy SOL
3. Withdraw → Paste Phantom address → Solana network

### Option C: Buy in Phantom (fastest)
1. Open Phantom
2. Click "Buy"
3. Choose amount
4. Pay with card

**Wait for SOL to arrive** (usually 1-5 minutes)

---

## Step 3: Claude API Key 🤖

This powers the AI brain.

1. Go to [console.anthropic.com](https://console.anthropic.com)
2. Sign up / Log in
3. Click "API Keys" in sidebar
4. Click "Create Key"
5. Name it "sniper-bot"
6. **Copy the key** (starts with `sk-ant-`)
7. Add billing: Settings → Billing → Add $10

---

## Step 4: Configure & Run 🚀

### In Terminal:

```bash
# Go to bot folder
cd /workspaces/asher/solana_sniper_bot

# Install dependencies (first time only)
pip install -r requirements.txt

# Copy config template
cp .env.example .env
```

### Edit .env file:

```bash
nano .env
```

### Fill in your keys:

```env
# Paste your private key from Phantom
PRIVATE_KEY=your_private_key_here_no_quotes

# Paste your Claude API key
CLAUDE_API_KEY=sk-ant-your-key-here

# Optional: Use a faster RPC (free ones work but can be slow)
SOLANA_RPC_URL=https://api.mainnet-beta.solana.com
```

**That's it!** No Axiom key needed - we use DexScreener (free!)

Save: `Ctrl+O`, `Enter`, `Ctrl+X`

### Run the bot:

```bash
python bot.py
```

---

## ✅ Success Looks Like:

```
════════════════════════════════════════════════════════════
🚀 STARTING ASHER'S MEME COIN SNIPER BOT
════════════════════════════════════════════════════════════
📊 Token Monitor initialized with Asher's filters
   Min Liquidity: $8000
   Min Volume: $5000
   Market Cap: $10000 - $10000000
   Min Transactions: 80
✅ Bot initialized successfully!
🔑 Wallet: 7xKXn...youraddress
💰 Balance: 0.5 SOL
🔄 Starting 24/7 token monitoring...
🔍 Fetching new tokens from Axiom...
```

---

## 🛑 If Something Goes Wrong

### "No module named X"
```bash
pip install -r requirements.txt
```

### "Invalid API key"
- Make sure no extra spaces in .env
- Check key is complete (copy again)

### "Insufficient balance"
- Need more SOL in wallet
- Wait for transfer to complete

### "Rate limited"
- Normal, bot will retry
- Consider getting premium RPC

### Bot not finding tokens
- This is normal when market is quiet
- Bot only trades when it finds safe opportunities

---

## 🎯 What Happens Next

The bot will:
1. Scan Axiom for trending meme coins (every 15 seconds)
2. Filter out risky tokens (rugpulls, low liquidity)
3. Analyze charts with AI
4. Only trade when confidence is HIGH
5. Auto-set profit target (+20%) and stop loss (-10%)
6. Monitor positions and exit automatically

**You can leave it running!** 

For 24/7 operation, see the Railway deployment guide.

---

## 💡 Tips for Tonight

1. **Start small** - Bot defaults to max $150/trade
2. **Watch the logs** - Learn what it's looking at
3. **Don't panic** - It may take time to find opportunities
4. **Check balance** - Make sure you have enough SOL for fees

---

## 📊 What Meme Coins Will It Buy?

The bot looks for tokens on:
- **Pump.fun** - Most popular Solana meme launcher
- **Moonshot** - Another popular platform
- **Bonk ecosystem** - Established meme coins

With these requirements:
- ✅ At least $8,000 liquidity
- ✅ At least $5,000 volume
- ✅ Market cap $10K-$10M (growth potential)
- ✅ At least 80 transactions (real activity)
- ✅ EMA 50 > EMA 200 (uptrend)
- ✅ AI confidence > 70%

---

## Good luck! 🚀

*Remember: Only trade what you can afford to lose. Meme coins are high risk.*
