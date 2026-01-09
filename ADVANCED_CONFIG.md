"""
Advanced Configuration Options for Solana Sniper Bot

Customize bot behavior without modifying code
"""

# === TOKEN MONITORING ===

# Minimum liquidity for a token to be considered (in USD)
MIN_LIQUIDITY_USD = 1000

# Minimum token age in seconds (avoid brand new tokens with no history)
TOKEN_AGE_MIN_SECONDS = 0

# Maximum token age in seconds (only look at recent launches)
TOKEN_AGE_MAX_SECONDS = 300  # 5 minutes

# Check for new tokens every N seconds
CHECK_INTERVAL_SECONDS = 30

# === TRADING PARAMETERS ===

# Maximum SOL to spend per buy order
MAX_BUY_AMOUNT_SOL = 0.1

# Profit target percentage (sell when profit reached)
PROFIT_TARGET_PERCENT = 50  # Sell at 50% gain

# Stop loss percentage (sell to prevent further losses)
STOP_LOSS_PERCENT = 10  # Sell at 10% loss

# Slippage tolerance for swaps (in basis points)
SLIPPAGE_BPS = 500  # 5%

# === TECHNICAL ANALYSIS ===

# EMA periods
EMA_50_PERIOD = 50
EMA_200_PERIOD = 200

# Volatility threshold (skip trades with extreme volatility)
MAX_VOLATILITY = 100.0  # Percentage

# Minimum trend strength (RSI threshold)
MIN_TREND_STRENGTH = 30

# === AI VISION SETTINGS ===

# Minimum AI confidence to execute trade (0-100)
MIN_AI_CONFIDENCE = 60

# AI Model to use
AI_MODEL = "claude-3-5-sonnet-20241022"

# Max tokens to analyze in parallel
MAX_PARALLEL_ANALYSES = 5

# === POSITION MANAGEMENT ===

# Max number of open positions
MAX_OPEN_POSITIONS = 5

# Hold time before auto-selling if no other signal (in seconds)
MAX_HOLD_TIME_SECONDS = 3600  # 1 hour

# Scale out strategy: sell portion at each target
SCALE_OUT_ENABLED = True
SCALE_OUT_TARGETS = [
    {"percent_gain": 25, "sell_percent": 0.33},  # Sell 33% at 25% gain
    {"percent_gain": 50, "sell_percent": 0.33},  # Sell 33% at 50% gain
    {"percent_gain": 100, "sell_percent": 0.34}, # Sell remaining at 100% gain
]

# === RISK MANAGEMENT ===

# Daily loss limit (stop trading if lost this much in a day)
DAILY_LOSS_LIMIT_SOL = 0.5

# Risk/reward ratio minimum (1:2 means risk 1 to make 2)
MIN_RISK_REWARD_RATIO = 1.5

# Position size based on account balance
POSITION_SIZE_PERCENT = 10  # Use 10% of balance per trade

# === FILTERING ===

# Exclude tokens with creator balance (likely rug pull)
EXCLUDE_HIGH_CREATOR_BALANCE = True
CREATOR_BALANCE_THRESHOLD = 0.3  # If creator owns 30%+

# Exclude tokens with no trading volume
MIN_TRADE_COUNT = 10

# Exclude tokens where team/dev has lock
REQUIRE_LP_LOCK = False

# === NOTIFICATION SETTINGS ===

# Send alerts via Telegram/Discord (requires setup)
ENABLE_NOTIFICATIONS = False
TELEGRAM_BOT_TOKEN = ""
TELEGRAM_CHAT_ID = ""
DISCORD_WEBHOOK_URL = ""

# Log level
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR

# === ADVANCED OPTIONS ===

# Use sniper mode (more aggressive, higher risk)
SNIPER_MODE = False

# Memecoin boost (extra confidence for meme tokens)
MEMECOIN_BOOST_ENABLED = True

# Use multi-timeframe analysis
MULTI_TIMEFRAME_ENABLED = True
TIMEFRAMES = ["1m", "5m", "15m"]

# Correlation trading (buy related tokens together)
CORRELATION_TRADING = False

# Whale alert integration
WHALE_ALERT_ENABLED = False
WHALE_ALERT_THRESHOLD_SOL = 10.0
