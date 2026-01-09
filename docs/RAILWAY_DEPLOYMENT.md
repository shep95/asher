# 🚀 Railway Deployment Guide

## Deploy Asher's Meme Coin Sniper Bot to Railway (24/7 Operation)

---

### Prerequisites

1. **Railway Account**: Sign up at [railway.app](https://railway.app)
2. **GitHub Account**: For connecting your repository
3. **API Keys Ready**:
   - Anthropic Claude API key
   - Axiom API key (for token monitoring)
   - Solana wallet private key

---

### Step 1: Prepare Your Repository

1. Push the bot code to a GitHub repository
2. Ensure all files are present:
   - `bot.py`
   - `Dockerfile`
   - `railway.toml`
   - `requirements.txt`
   - `modules/` directory
   - `config/` directory

---

### Step 2: Create Railway Project

1. Go to [Railway Dashboard](https://railway.app/dashboard)
2. Click **"New Project"**
3. Select **"Deploy from GitHub repo"**
4. Connect your GitHub account (if not already connected)
5. Select the repository containing the bot

---

### Step 3: Configure Environment Variables

In your Railway project, go to **Variables** tab and add:

#### Required Variables:
```
PRIVATE_KEY=your_solana_private_key_base58
CLAUDE_API_KEY=your_anthropic_api_key
AXIOM_API_KEY=your_axiom_api_key
SOLANA_RPC_URL=https://api.mainnet-beta.solana.com
```

#### Trading Rules (Asher's Settings):
```
MAX_TRADE_USD=150.00
CAPITAL_ALLOCATION_PERCENT=50
MIN_AI_CONFIDENCE=70
MIN_CONVICTION_LEVEL=MEDIUM
MIN_RISK_REWARD_RATIO=2.0
PRODUCTION_MODE=true
```

#### 24/7 Operation:
```
AUTO_RESTART_ON_ERROR=true
DAILY_LOSS_LIMIT_USD=500
MAX_CONSECUTIVE_ERRORS=5
```

#### Optional - Notifications:
```
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
TELEGRAM_CHAT_ID=your_telegram_chat_id
DISCORD_WEBHOOK_URL=your_discord_webhook_url
```

---

### Step 4: Deploy

1. Railway will automatically detect the `Dockerfile` and build
2. Once built, the bot will start automatically
3. Check the **Deployments** tab for logs

---

### Step 5: Monitor Health

The bot exposes two endpoints:

- **Health Check**: `https://your-app.railway.app/health`
- **Status**: `https://your-app.railway.app/status`

Railway uses the `/health` endpoint to monitor the bot and restart if unhealthy.

---

### Step 6: View Logs

1. Go to your Railway project
2. Click on the deployment
3. View real-time logs
4. Look for:
   - `✅ Bot initialized successfully!`
   - `🔄 Starting 24/7 token monitoring...`
   - `🔍 Fetching new tokens from Axiom...`

---

## 🛡️ Security Best Practices

### 1. Private Key Security
- **NEVER** commit your private key to GitHub
- Use Railway's environment variables (encrypted at rest)
- Consider using a dedicated trading wallet with limited funds

### 2. Rate Limiting
- The bot has built-in rate limiting
- Respects API limits for Claude, Axiom, and Solana RPC

### 3. Daily Loss Limits
- Set `DAILY_LOSS_LIMIT_USD` to protect capital
- Bot will pause trading if limit is hit

### 4. Production Mode
- Set `PRODUCTION_MODE=true` for extra safety checks
- Includes additional validation before trades

---

## 🔧 Troubleshooting

### Bot Not Starting
1. Check deployment logs for errors
2. Verify all required environment variables are set
3. Ensure `PRIVATE_KEY` is valid Base58 format

### Health Check Failing
1. Check if port 8080 is available
2. Review logs for startup errors
3. Verify Docker build completed successfully

### No Trades Executing
1. Check `MIN_AI_CONFIDENCE` threshold
2. Verify `MIN_LIQUIDITY_USD` isn't too high
3. Review AI analysis logs for rejections

### High Error Rate
1. Check Solana RPC endpoint (may need premium RPC)
2. Verify API keys are valid and have quota
3. Review `ERROR_COOLDOWN_SECONDS` setting

---

## 📊 Monitoring Commands

### Check Bot Status (via API)
```bash
curl https://your-app.railway.app/status
```

### Check Health
```bash
curl https://your-app.railway.app/health
```

---

## 💡 Tips for 24/7 Operation

1. **Use Premium RPC**: Free RPC endpoints have rate limits. Consider:
   - Helius
   - QuickNode
   - Alchemy

2. **Monitor Regularly**: Set up Discord/Telegram notifications

3. **Start Small**: Begin with small `MAX_TRADE_USD` until confident

4. **Track Performance**: Review daily P&L in status endpoint

5. **Keep Capital Safe**: Never use your main wallet for trading

---

## 🆘 Support

For issues or questions:
1. Check Railway logs first
2. Review the error messages
3. Adjust configuration based on the issue

---

**Happy Trading! 🚀**
