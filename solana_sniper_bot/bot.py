import asyncio
import json
from typing import Optional, Dict, List
from datetime import datetime, timedelta
from aiohttp import web
from modules.logger import setup_logger
from modules.solana_client import SolanaClient
from modules.jupiter_swap import JupiterSwap
from modules.token_monitor import TokenMonitor
from modules.technical_analysis import TechnicalAnalyzer
from modules.ai_vision import AIVisionAnalyzer
from modules.chart_generator import ChartGenerator
from modules.trading_engine import TradingEngine
from config.settings import settings, calculate_trade_amount, validate_risk_reward, get_conviction_priority

logger = setup_logger(__name__)

# =============================================================================
# 🚀 ASHER'S SOLANA MEME COIN SNIPER BOT
# 24/7 Railway Deployment with Claude Opus Three-Brain AI
# =============================================================================

class HealthCheckServer:
    """HTTP server for Railway health checks"""
    
    def __init__(self, bot: 'MemecoinSniperBot'):
        self.bot = bot
        self.app = web.Application()
        self.app.router.add_get('/health', self.health_check)
        self.app.router.add_get('/status', self.status)
        self.runner = None
    
    async def health_check(self, request) -> web.Response:
        """Health check endpoint for Railway"""
        return web.json_response({
            "status": "healthy",
            "timestamp": datetime.utcnow().isoformat(),
            "uptime_seconds": self.bot.get_uptime()
        })
    
    async def status(self, request) -> web.Response:
        """Detailed status endpoint"""
        return web.json_response(self.bot.get_status())
    
    async def start(self, port: int = 8080):
        """Start the health check server"""
        self.runner = web.AppRunner(self.app)
        await self.runner.setup()
        site = web.TCPSite(self.runner, '0.0.0.0', port)
        await site.start()
        logger.info(f"Health check server running on port {port}")
    
    async def stop(self):
        """Stop the health check server"""
        if self.runner:
            await self.runner.cleanup()


class MemecoinSniperBot:
    """
    🧠 Asher's Three-Brain Meme Coin Sniper Bot
    
    Features:
    - Claude Opus AI with Three-Brain personality system
    - EMA 50/200 technical analysis
    - Automatic buy/sell execution via Jupiter
    - 24/7 Railway deployment support
    - Smart capital management ($150 max, 50% allocation)
    - 2R minimum risk/reward validation
    """
    
    def __init__(self):
        logger.info("═" * 60)
        logger.info("🚀 INITIALIZING ASHER'S MEME COIN SNIPER BOT")
        logger.info("═" * 60)
        
        # Track startup time for uptime calculation
        self.start_time = datetime.utcnow()
        
        # Error tracking for 24/7 operation
        self.consecutive_errors = 0
        self.daily_pnl = 0.0
        self.trades_today = 0
        self.last_error_time = None
        
        # Initialize clients
        logger.info("Initializing Solana client...")
        self.solana_client = SolanaClient(
            rpc_url=settings.solana_rpc_url,
            private_key=settings.private_key
        )
        
        logger.info("Initializing Jupiter DEX client...")
        self.jupiter = JupiterSwap()
        
        logger.info("Initializing Axiom token monitor...")
        self.token_monitor = TokenMonitor(
            axiom_api_key=settings.axiom_api_key,
            axiom_api_url=settings.axiom_api_url
        )
        
        logger.info("Initializing Claude Opus AI Vision (Three-Brain System)...")
        self.ai_vision = AIVisionAnalyzer(
            api_key=settings.claude_api_key
        )
        
        logger.info("Initializing trading engine...")
        self.trading_engine = TradingEngine(
            solana_client=self.solana_client,
            jupiter=self.jupiter,
            max_buy_amount_sol=settings.max_buy_amount_sol,
            profit_target_percent=settings.profit_target_percent,
            stop_loss_percent=settings.stop_loss_percent
        )
        
        self.chart_generator = ChartGenerator()
        
        # State tracking
        self.analyzed_tokens = {}
        self.price_history = {}
        self.sol_price = 150.0  # Default SOL price, will be updated
        
        # Log configuration
        logger.info("═" * 60)
        logger.info("📊 CONFIGURATION:")
        logger.info(f"  • Max Trade: ${settings.max_trade_usd}")
        logger.info(f"  • Capital Allocation: {settings.capital_allocation_percent}%")
        logger.info(f"  • Min AI Confidence: {settings.min_ai_confidence}%")
        logger.info(f"  • Min Conviction: {settings.min_conviction_level}")
        logger.info(f"  • Min R:R Ratio: {settings.min_risk_reward_ratio}")
        logger.info(f"  • Production Mode: {settings.production_mode}")
        logger.info("═" * 60)
        logger.info("✅ Bot initialized successfully!")
        logger.info(f"🔑 Wallet: {self.solana_client.public_key}")
        
        try:
            balance = self.solana_client.get_balance()
            logger.info(f"💰 Balance: {balance} SOL")
        except Exception as e:
            logger.warning(f"Could not fetch balance: {e}")
    
    def get_uptime(self) -> float:
        """Get bot uptime in seconds"""
        return (datetime.utcnow() - self.start_time).total_seconds()
    
    async def update_sol_price(self):
        """Update SOL price for capital calculations using Jupiter Price API"""
        try:
            # Get real SOL price from Jupiter
            price = await self.jupiter.get_sol_price()
            if price:
                self.sol_price = price
                logger.debug(f"💵 SOL Price updated: ${self.sol_price:.2f}")
        except Exception as e:
            logger.warning(f"Could not update SOL price: {e}, using ${self.sol_price:.2f}")
    
    async def check_daily_limits(self) -> bool:
        """Check if daily loss limit has been hit"""
        if self.daily_pnl < -settings.daily_loss_limit_usd:
            logger.warning(f"⚠️ DAILY LOSS LIMIT HIT: ${abs(self.daily_pnl):.2f}")
            logger.warning("Bot will pause trading until reset")
            return False
        return True
    
    async def check_max_positions(self) -> bool:
        """Check if max concurrent positions reached"""
        open_count = len(self.trading_engine.get_open_positions())
        if open_count >= settings.max_concurrent_positions:
            logger.info(f"Max positions reached ({open_count}/{settings.max_concurrent_positions})")
            return False
        return True
    
    async def monitor_tokens(self):
        """Main loop: Monitor new tokens and execute trades (24/7)"""
        logger.info("🔄 Starting token monitoring loop...")
        
        while True:
            try:
                # Reset error counter on successful iteration
                self.consecutive_errors = 0
                
                # Check daily limits
                if not await self.check_daily_limits():
                    logger.info("Trading paused due to daily limits. Sleeping 1 hour...")
                    await asyncio.sleep(3600)
                    continue
                
                # Update SOL price
                await self.update_sol_price()
                
                # Get new tokens from Axiom
                logger.info("🔍 Fetching new tokens from Axiom...")
                new_tokens = await self.token_monitor.get_new_tokens(
                    min_age_seconds=settings.token_age_min_seconds,
                    max_age_seconds=settings.token_age_max_seconds,
                    min_liquidity_usd=settings.min_liquidity_usd
                )
                
                logger.info(f"Found {len(new_tokens)} new tokens")
                
                # Process each token
                for token in new_tokens:
                    # Check position limits before analyzing
                    if not await self.check_max_positions():
                        break
                    await self.analyze_and_trade_token(token)
                
                # Check existing positions
                await self.check_open_positions()
                
                # Wait before next check
                await asyncio.sleep(settings.check_interval_seconds)
            
            except Exception as e:
                self.consecutive_errors += 1
                self.last_error_time = datetime.utcnow()
                logger.error(f"❌ Error in monitor loop: {e}")
                
                # Check if too many consecutive errors
                if self.consecutive_errors >= settings.max_consecutive_errors:
                    logger.error(f"⚠️ Too many consecutive errors ({self.consecutive_errors})")
                    logger.info(f"Cooling down for {settings.error_cooldown_seconds} seconds...")
                    await asyncio.sleep(settings.error_cooldown_seconds)
                    self.consecutive_errors = 0
                else:
                    await asyncio.sleep(settings.check_interval_seconds)
    
    async def analyze_and_trade_token(self, token: Dict):
        """Analyze a token using Three-Brain AI and execute trade if conditions met"""
        try:
            mint = token.get("mint")
            name = token.get("name", "Unknown")
            
            logger.info(f"")
            logger.info(f"🔬 Analyzing: {name}")
            logger.info(f"   Mint: {mint}")
            
            # Skip if already analyzed
            if mint in self.analyzed_tokens:
                logger.debug(f"Token {mint} already analyzed, skipping")
                return
            
            # Get chart data
            chart_data = await self.token_monitor.get_token_chart_data(mint)
            
            if not chart_data:
                logger.warning(f"Could not get chart data for {mint}")
                return
            
            # Extract price history
            candles = chart_data.get("candles", [])
            if len(candles) < 50:  # Reduced minimum for meme coins
                logger.warning(f"Not enough candles for {mint}: {len(candles)} < 50")
                return
            
            prices = [float(candle.get("close", 0)) for candle in candles]
            self.price_history[mint] = prices
            
            # Technical Analysis (EMA 50/200)
            signal = TechnicalAnalyzer.get_signal(prices)
            
            if not signal:
                logger.warning(f"Could not get technical signal for {mint}")
                return
            
            logger.info(f"📊 Technical Signal for {name}:")
            logger.info(f"   • Price: ${signal['current_price']:.8f}")
            logger.info(f"   • EMA 50: ${signal['ema_50']:.8f}")
            logger.info(f"   • EMA 200: ${signal['ema_200']:.8f}" if signal['ema_200'] else "   • EMA 200: N/A")
            logger.info(f"   • Bullish: {signal['bullish']}")
            logger.info(f"   • Golden Cross: {signal['golden_cross']}")
            
            # Add trend strength and volatility
            trend = TechnicalAnalyzer.analyze_trend_strength(prices)
            volatility = TechnicalAnalyzer.calculate_volatility(prices)
            
            signal['trend_strength'] = trend.get('trend', 'unknown')
            signal['volatility'] = volatility
            
            # Generate chart for AI analysis
            ema_50, ema_200 = TechnicalAnalyzer.calculate_ema_50_200(prices)
            chart_image = self.chart_generator.generate_chart(
                prices=prices,
                ema_50=ema_50 or [],
                ema_200=ema_200 or [],
                token_name=name
            )
            
            # 🧠 THREE-BRAIN AI VISION ANALYSIS
            ai_analysis = None
            if chart_image:
                logger.info(f"🧠 Running Three-Brain AI analysis for {name}...")
                ai_analysis = await self.ai_vision.analyze_chart(
                    chart_image=chart_image,
                    token_name=name,
                    technical_data=signal
                )
                
                if ai_analysis:
                    logger.info(f"")
                    logger.info(f"🎯 AI ANALYSIS RESULT FOR {name}:")
                    logger.info(f"   • Recommendation: {ai_analysis.get('recommendation')}")
                    logger.info(f"   • Conviction: {ai_analysis.get('conviction')}")
                    logger.info(f"   • Confidence: {ai_analysis.get('confidence')}%")
                    logger.info(f"   • Market Phase: {ai_analysis.get('market_phase', 'N/A')}")
                    logger.info(f"   • Risk Level: {ai_analysis.get('risk_level', 'N/A')}")
                    
                    if ai_analysis.get('direction_reasoning'):
                        logger.info(f"   • Reasoning: {ai_analysis.get('direction_reasoning')[:100]}...")
                    
                    if ai_analysis.get('warnings'):
                        for warning in ai_analysis.get('warnings', []):
                            logger.warning(f"   ⚠️ {warning}")
            
            # Make trading decision using Three-Brain analysis
            await self.make_trading_decision(
                mint=mint,
                token_name=name,
                technical_signal=signal,
                ai_analysis=ai_analysis
            )
            
            # Mark as analyzed
            self.analyzed_tokens[mint] = {
                "timestamp": datetime.utcnow(),
                "signal": signal,
                "ai_analysis": ai_analysis
            }
        
        except Exception as e:
            logger.error(f"Error analyzing token {token.get('mint')}: {e}")
    
    async def make_trading_decision(
        self,
        mint: str,
        token_name: str,
        technical_signal: Dict,
        ai_analysis: Optional[Dict] = None
    ):
        """
        Make buy/sell decision based on Three-Brain AI analysis
        
        Trading Rules:
        - Max $150 per trade
        - 50% capital allocation
        - Minimum 2R risk/reward
        - AI confidence threshold
        - Conviction level filter
        """
        try:
            current_price = technical_signal.get('current_price', 0)
            
            # Get AI trading decision
            ai_recommends_buy = False
            ai_confidence = 0
            ai_conviction = "LOW"
            
            if ai_analysis:
                recommendation = ai_analysis.get('recommendation', 'HOLD')
                ai_recommends_buy = recommendation == 'BUY'
                ai_confidence = ai_analysis.get('confidence', 0)
                ai_conviction = ai_analysis.get('conviction', 'LOW')
                
                # Extract risk/reward levels from AI
                entry_price = ai_analysis.get('entry_price')
                stop_loss = ai_analysis.get('stop_loss')
                take_profit = ai_analysis.get('take_profit_1')
            
            # ══════════════════════════════════════════════════════════════
            # CHECK BUY CONDITIONS
            # ══════════════════════════════════════════════════════════════
            
            # Technical conditions (EMA alignment per Brain 3)
            ema_alignment = ai_analysis.get('ema_alignment', {}) if ai_analysis else {}
            price_above_200 = ema_alignment.get('price_vs_200') == 'above' or technical_signal.get('bullish', False)
            trend_bias_bullish = ema_alignment.get('trend_bias') == 'bullish'
            
            # AI conditions
            meets_confidence = ai_confidence >= settings.min_ai_confidence
            meets_conviction = get_conviction_priority(ai_conviction) >= get_conviction_priority(settings.min_conviction_level)
            
            # Risk/Reward validation (Brain 3: 2R minimum)
            meets_risk_reward = True
            if entry_price and stop_loss and take_profit:
                meets_risk_reward = validate_risk_reward(entry_price, stop_loss, take_profit)
            
            # Risk level check
            risk_level = ai_analysis.get('risk_level', 'HIGH') if ai_analysis else 'EXTREME'
            acceptable_risk = risk_level in ['LOW', 'MEDIUM', 'HIGH']  # Not EXTREME
            
            # Log decision factors
            logger.info(f"")
            logger.info(f"📋 TRADE DECISION FACTORS for {token_name}:")
            logger.info(f"   • AI Recommends Buy: {ai_recommends_buy}")
            logger.info(f"   • Confidence ({ai_confidence}% >= {settings.min_ai_confidence}%): {meets_confidence}")
            logger.info(f"   • Conviction ({ai_conviction} >= {settings.min_conviction_level}): {meets_conviction}")
            logger.info(f"   • Price Above 200 EMA: {price_above_200}")
            logger.info(f"   • Meets 2R Minimum: {meets_risk_reward}")
            logger.info(f"   • Acceptable Risk: {acceptable_risk}")
            
            # Final buy decision
            if (ai_recommends_buy and 
                meets_confidence and 
                meets_conviction and 
                meets_risk_reward and
                acceptable_risk):
                
                logger.info(f"")
                logger.info(f"✅ BUY SIGNAL CONFIRMED for {token_name}!")
                
                # Calculate trade amount (Asher's rules: 50% capital, max $150)
                try:
                    balance = self.solana_client.get_balance()
                    capital_usd = balance * self.sol_price
                    trade_amount_sol = calculate_trade_amount(capital_usd, self.sol_price)
                except Exception as e:
                    logger.warning(f"Could not calculate trade amount: {e}")
                    trade_amount_sol = settings.max_buy_amount_sol * 0.5
                
                logger.info(f"   Trade Amount: {trade_amount_sol:.4f} SOL (${trade_amount_sol * self.sol_price:.2f})")
                
                # Execute buy
                result = await self.trading_engine.execute_buy(
                    token_mint=mint,
                    amount_sol=trade_amount_sol,
                    current_price=current_price,
                    ai_analysis=ai_analysis
                )
                
                if result:
                    self.trades_today += 1
                    logger.info(f"🎉 Successfully bought {token_name}")
                    return
            else:
                logger.info(f"❌ No buy signal for {token_name} - conditions not met")
            
            # ══════════════════════════════════════════════════════════════
            # CHECK SELL CONDITIONS
            # ══════════════════════════════════════════════════════════════
            
            # Check for SELL signals
            ai_recommends_sell = ai_analysis and ai_analysis.get('recommendation') == 'SELL'
            death_cross = technical_signal.get('death_cross', False)
            
            if (death_cross or ai_recommends_sell) and mint in self.trading_engine.get_open_positions():
                reason = "death_cross" if death_cross else "ai_recommendation"
                logger.info(f"⚠️ SELL SIGNAL for {token_name} (Reason: {reason})")
                
                result = await self.trading_engine.execute_sell(
                    token_mint=mint,
                    current_price=current_price,
                    reason=reason
                )
                
                if result:
                    pnl = result.get('profit_loss_percent', 0)
                    self.daily_pnl += pnl
                    logger.info(f"Sold {token_name} | P&L: {pnl:.2f}%")
        
        except Exception as e:
            logger.error(f"Error making trading decision for {mint}: {e}")
    
    async def check_open_positions(self):
        """Check if any open positions hit profit targets or stop losses"""
        try:
            open_positions = self.trading_engine.get_open_positions()
            
            for token_mint, position in open_positions.items():
                if token_mint not in self.price_history:
                    continue
                
                prices = self.price_history[token_mint]
                current_price = prices[-1] if prices else 0
                
                # Check targets
                result = self.trading_engine.check_position_targets(token_mint, current_price)
                
                if result == "profit_target":
                    sell_result = await self.trading_engine.execute_sell(
                        token_mint=token_mint,
                        current_price=current_price,
                        reason="profit_target"
                    )
                    if sell_result:
                        pnl = sell_result.get('profit_loss_percent', 0)
                        self.daily_pnl += pnl
                        logger.info(f"🎯 Profit target hit! P&L: {pnl:.2f}%")
                        
                elif result == "stop_loss":
                    sell_result = await self.trading_engine.execute_sell(
                        token_mint=token_mint,
                        current_price=current_price,
                        reason="stop_loss"
                    )
                    if sell_result:
                        pnl = sell_result.get('profit_loss_percent', 0)
                        self.daily_pnl += pnl
                        logger.warning(f"🛑 Stop loss hit! P&L: {pnl:.2f}%")
        
        except Exception as e:
            logger.error(f"Error checking open positions: {e}")
    
    def get_status(self) -> Dict:
        """Get comprehensive bot status"""
        return {
            "bot_name": "Asher's Meme Coin Sniper",
            "version": "2.0.0",
            "status": "running",
            "timestamp": datetime.utcnow().isoformat(),
            "uptime_seconds": self.get_uptime(),
            "uptime_formatted": str(timedelta(seconds=int(self.get_uptime()))),
            "wallet": str(self.solana_client.public_key),
            "configuration": {
                "max_trade_usd": settings.max_trade_usd,
                "capital_allocation": f"{settings.capital_allocation_percent}%",
                "min_ai_confidence": settings.min_ai_confidence,
                "min_conviction": settings.min_conviction_level,
                "production_mode": settings.production_mode
            },
            "trading_stats": {
                "tokens_analyzed": len(self.analyzed_tokens),
                "open_positions": len(self.trading_engine.get_open_positions()),
                "total_positions": len(self.trading_engine.get_positions()),
                "trades_today": self.trades_today,
                "daily_pnl": f"{self.daily_pnl:.2f}%"
            },
            "health": {
                "consecutive_errors": self.consecutive_errors,
                "last_error": self.last_error_time.isoformat() if self.last_error_time else None,
                "daily_loss_limit": f"${settings.daily_loss_limit_usd}",
                "daily_loss_remaining": f"${settings.daily_loss_limit_usd + self.daily_pnl:.2f}"
            }
        }


async def main():
    """
    Main entry point for Asher's Meme Coin Sniper Bot
    Designed for 24/7 Railway deployment
    """
    try:
        logger.info("═" * 60)
        logger.info("🚀 STARTING ASHER'S MEME COIN SNIPER BOT")
        logger.info("═" * 60)
        
        # Initialize bot
        bot = MemecoinSniperBot()
        
        # Initialize health check server for Railway
        health_server = HealthCheckServer(bot)
        
        # Log initial status
        logger.info("")
        logger.info("📊 Initial Status:")
        logger.info(json.dumps(bot.get_status(), indent=2))
        logger.info("")
        
        # Start health check server (for Railway)
        await health_server.start(port=8080)
        
        # Start monitoring (runs forever)
        logger.info("🔄 Starting 24/7 token monitoring...")
        await bot.monitor_tokens()
    
    except KeyboardInterrupt:
        logger.info("")
        logger.info("⚠️ Bot shutdown requested by user")
        logger.info("Final status:")
        logger.info(json.dumps(bot.get_status(), indent=2))
    except Exception as e:
        logger.error(f"❌ Fatal error: {e}")
        if settings.auto_restart_on_error:
            logger.info("Auto-restart enabled. Restarting in 10 seconds...")
            await asyncio.sleep(10)
            await main()  # Restart
        else:
            raise


if __name__ == "__main__":
    asyncio.run(main())
