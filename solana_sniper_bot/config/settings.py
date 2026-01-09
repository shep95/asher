import os
from dotenv import load_dotenv
from pydantic import BaseSettings

load_dotenv()

class Settings(BaseSettings):
    # ==========================================================================
    # SOLANA CONFIGURATION
    # ==========================================================================
    solana_rpc_url: str = os.getenv("SOLANA_RPC_URL", "https://api.mainnet-beta.solana.com")
    private_key: str = os.getenv("PRIVATE_KEY", "")
    commitment: str = os.getenv("COMMITMENT", "confirmed")
    
    # ==========================================================================
    # API KEYS
    # ==========================================================================
    # Token monitoring uses DexScreener (FREE - no API key needed!)
    axiom_api_key: str = os.getenv("AXIOM_API_KEY", "not_needed")
    axiom_api_url: str = os.getenv("AXIOM_API_URL", "https://api.dexscreener.com")
    claude_api_key: str = os.getenv("CLAUDE_API_KEY", "")
    
    # ==========================================================================
    # 💰 ASHER'S TRADING RULES - CAPITAL MANAGEMENT
    # ==========================================================================
    
    # Maximum amount per trade in USD ($150 max)
    max_trade_usd: float = float(os.getenv("MAX_TRADE_USD", "150.00"))
    
    # What percentage of capital to use per trade (50% default)
    capital_allocation_percent: float = float(os.getenv("CAPITAL_ALLOCATION_PERCENT", "50"))
    
    # Minimum liquidity required before trading
    min_liquidity_usd: float = float(os.getenv("MIN_LIQUIDITY_USD", "5000"))
    
    # Maximum buy amount in SOL (fallback if USD calculation fails)
    max_buy_amount_sol: float = float(os.getenv("MAX_BUY_AMOUNT_SOL", "1.0"))
    
    # ==========================================================================
    # 📊 PROFIT & LOSS RULES (Brain 3 - EMA Strategy: 2R Minimum)
    # ==========================================================================
    
    # Default profit target (can be overridden by AI analysis)
    profit_target_percent: float = float(os.getenv("PROFIT_TARGET_PERCENT", "20"))
    
    # Default stop loss percentage
    stop_loss_percent: float = float(os.getenv("STOP_LOSS_PERCENT", "10"))
    
    # Minimum Risk:Reward ratio required (2R = 1:2)
    min_risk_reward_ratio: float = float(os.getenv("MIN_RISK_REWARD_RATIO", "2.0"))
    
    # Enable trailing stop loss
    enable_trailing_stop: bool = os.getenv("ENABLE_TRAILING_STOP", "true").lower() == "true"
    trailing_stop_percent: float = float(os.getenv("TRAILING_STOP_PERCENT", "5"))
    
    # ==========================================================================
    # 🎯 AI ANALYSIS THRESHOLDS
    # ==========================================================================
    
    # Minimum AI confidence to enter trade
    min_ai_confidence: int = int(os.getenv("MIN_AI_CONFIDENCE", "70"))
    
    # Minimum conviction level ("LOW", "MEDIUM", "HIGH")
    min_conviction_level: str = os.getenv("MIN_CONVICTION_LEVEL", "MEDIUM")
    
    # Auto-trade only on HIGH conviction (True = more conservative)
    auto_trade_high_conviction_only: bool = os.getenv("AUTO_TRADE_HIGH_CONVICTION", "false").lower() == "true"
    
    # ==========================================================================
    # 🔍 TOKEN MONITORING SETTINGS
    # ==========================================================================
    
    # How often to check for new tokens (seconds)
    check_interval_seconds: int = int(os.getenv("CHECK_INTERVAL_SECONDS", "15"))
    
    # Token age filters (in seconds)
    token_age_min_seconds: int = int(os.getenv("TOKEN_AGE_MIN_SECONDS", "0"))
    token_age_max_seconds: int = int(os.getenv("TOKEN_AGE_MAX_SECONDS", "600"))  # 10 minutes
    
    # Maximum concurrent positions
    max_concurrent_positions: int = int(os.getenv("MAX_CONCURRENT_POSITIONS", "3"))
    
    # ==========================================================================
    # 🚀 RAILWAY 24/7 OPERATION SETTINGS
    # ==========================================================================
    
    # Enable production mode (extra safety checks)
    production_mode: bool = os.getenv("PRODUCTION_MODE", "false").lower() == "true"
    
    # Health check interval (seconds)
    health_check_interval: int = int(os.getenv("HEALTH_CHECK_INTERVAL", "60"))
    
    # Auto-restart on error
    auto_restart_on_error: bool = os.getenv("AUTO_RESTART_ON_ERROR", "true").lower() == "true"
    
    # Maximum consecutive errors before pause
    max_consecutive_errors: int = int(os.getenv("MAX_CONSECUTIVE_ERRORS", "5"))
    
    # Error cooldown period (seconds)
    error_cooldown_seconds: int = int(os.getenv("ERROR_COOLDOWN_SECONDS", "300"))
    
    # Daily loss limit (USD) - bot pauses if reached
    daily_loss_limit_usd: float = float(os.getenv("DAILY_LOSS_LIMIT_USD", "500"))
    
    # Logging level for production
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    
    # ==========================================================================
    # 📱 NOTIFICATIONS (Optional)
    # ==========================================================================
    
    # Telegram notifications
    telegram_bot_token: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    telegram_chat_id: str = os.getenv("TELEGRAM_CHAT_ID", "")
    
    # Discord webhook
    discord_webhook_url: str = os.getenv("DISCORD_WEBHOOK_URL", "")
    
    class Config:
        env_file = ".env"

# Global settings instance
settings = Settings()

# ==========================================================================
# HELPER FUNCTIONS FOR CAPITAL CALCULATION
# ==========================================================================

def calculate_trade_amount(capital_usd: float, sol_price: float) -> float:
    """
    Calculate trade amount based on Asher's rules:
    - 50% of capital (or custom allocation)
    - Max $150 per trade
    - Return amount in SOL
    """
    # Calculate 50% of capital
    allocated_capital = capital_usd * (settings.capital_allocation_percent / 100)
    
    # Cap at maximum trade amount
    trade_amount_usd = min(allocated_capital, settings.max_trade_usd)
    
    # Convert to SOL
    trade_amount_sol = trade_amount_usd / sol_price
    
    return trade_amount_sol


def validate_risk_reward(entry: float, stop_loss: float, target: float) -> bool:
    """
    Validate that trade meets minimum 2R requirement
    """
    risk = abs(entry - stop_loss)
    reward = abs(target - entry)
    
    if risk == 0:
        return False
    
    rr_ratio = reward / risk
    return rr_ratio >= settings.min_risk_reward_ratio


def get_conviction_priority(conviction: str) -> int:
    """Map conviction levels to priority"""
    mapping = {"HIGH": 3, "MEDIUM": 2, "LOW": 1}
    return mapping.get(conviction.upper(), 0)
