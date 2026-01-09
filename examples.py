#!/usr/bin/env python3
"""
Example usage of the Solana Memecoin Sniper Bot

This demonstrates how to use the bot components independently
"""

import asyncio
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.settings import settings
from modules.logger import setup_logger
from modules.solana_client import SolanaClient
from modules.jupiter_swap import JupiterSwap
from modules.token_monitor import TokenMonitor
from modules.technical_analysis import TechnicalAnalyzer
from modules.ai_vision import AIVisionAnalyzer
from modules.chart_generator import ChartGenerator
from modules.trading_engine import TradingEngine

logger = setup_logger("examples")

async def example_1_check_wallet():
    """Example 1: Check wallet balance"""
    logger.info("\n" + "="*60)
    logger.info("EXAMPLE 1: Check Wallet Balance")
    logger.info("="*60)
    
    try:
        client = SolanaClient(
            rpc_url=settings.solana_rpc_url,
            private_key=settings.private_key
        )
        
        balance = client.get_balance()
        logger.info(f"Wallet: {client.public_key}")
        logger.info(f"Balance: {balance} SOL")
        
    except Exception as e:
        logger.error(f"Error: {e}")

async def example_2_technical_analysis():
    """Example 2: Perform technical analysis"""
    logger.info("\n" + "="*60)
    logger.info("EXAMPLE 2: Technical Analysis (EMA 50 & 200)")
    logger.info("="*60)
    
    try:
        # Simulate price data
        import numpy as np
        prices = list(np.linspace(0.5, 0.6, 200) + np.random.normal(0, 0.01, 200))
        
        # Get signal
        signal = TechnicalAnalyzer.get_signal(prices)
        
        if signal:
            logger.info(f"Price: ${signal['current_price']:.6f}")
            logger.info(f"EMA 50: ${signal['ema_50']:.6f}")
            logger.info(f"EMA 200: ${signal['ema_200']:.6f}")
            logger.info(f"Bullish (50 > 200): {signal['bullish']}")
            logger.info(f"Golden Cross: {signal['golden_cross']}")
            logger.info(f"Death Cross: {signal['death_cross']}")
            logger.info(f"EMA Distance: {signal['ema_distance_percent']:.2f}%")
        
        # Trend strength
        trend = TechnicalAnalyzer.analyze_trend_strength(prices)
        logger.info(f"Trend Strength: {trend.get('trend', 'N/A')}")
        
        # Volatility
        volatility = TechnicalAnalyzer.calculate_volatility(prices)
        logger.info(f"Volatility: {volatility:.4f}%")
    
    except Exception as e:
        logger.error(f"Error: {e}")

async def example_3_chart_generation():
    """Example 3: Generate price chart"""
    logger.info("\n" + "="*60)
    logger.info("EXAMPLE 3: Generate Price Chart")
    logger.info("="*60)
    
    try:
        import numpy as np
        
        # Generate sample data
        prices = list(np.linspace(0.5, 0.6, 300) + np.random.normal(0, 0.01, 300))
        
        # Calculate EMAs
        ema_50, ema_200 = TechnicalAnalyzer.calculate_ema_50_200(prices)
        
        # Generate chart
        chart_gen = ChartGenerator()
        chart_image = chart_gen.generate_chart(
            prices=prices,
            ema_50=ema_50 or [],
            ema_200=ema_200 or [],
            token_name="EXAMPLE_TOKEN"
        )
        
        if chart_image:
            # Save chart
            with open("/tmp/example_chart.png", "wb") as f:
                f.write(chart_image)
            logger.info("✅ Chart saved to /tmp/example_chart.png")
        else:
            logger.warning("Failed to generate chart")
    
    except Exception as e:
        logger.error(f"Error: {e}")

async def example_4_jupiter_api():
    """Example 4: Get quote from Jupiter"""
    logger.info("\n" + "="*60)
    logger.info("EXAMPLE 4: Jupiter DEX - Get Quote")
    logger.info("="*60)
    
    try:
        jupiter = JupiterSwap()
        
        # Get quote for swapping SOL to USDC
        sol_mint = "So11111111111111111111111111111111111111112"
        usdc_mint = "EPjFWaLb3odcccccccccccccccccccccccccccccccc"
        amount_lamports = int(0.1 * 1e9)  # 0.1 SOL
        
        quote = await jupiter.get_quote(
            input_mint=sol_mint,
            output_mint=usdc_mint,
            amount=amount_lamports
        )
        
        if quote:
            out_amount = float(quote.get('outAmount', 0)) / 1e6
            logger.info(f"Quote: 0.1 SOL → {out_amount:.2f} USDC")
        else:
            logger.warning("Failed to get quote")
    
    except Exception as e:
        logger.error(f"Error: {e}")

async def example_5_trading_engine():
    """Example 5: Trading engine setup"""
    logger.info("\n" + "="*60)
    logger.info("EXAMPLE 5: Trading Engine Setup")
    logger.info("="*60)
    
    try:
        client = SolanaClient(
            rpc_url=settings.solana_rpc_url,
            private_key=settings.private_key
        )
        
        jupiter = JupiterSwap()
        
        trading_engine = TradingEngine(
            solana_client=client,
            jupiter=jupiter,
            max_buy_amount_sol=settings.max_buy_amount_sol,
            profit_target_percent=settings.profit_target_percent,
            stop_loss_percent=settings.stop_loss_percent
        )
        
        logger.info(f"Max Buy: {settings.max_buy_amount_sol} SOL")
        logger.info(f"Profit Target: {settings.profit_target_percent}%")
        logger.info(f"Stop Loss: {settings.stop_loss_percent}%")
        logger.info(f"Open Positions: {len(trading_engine.get_open_positions())}")
        logger.info(f"Total Positions: {len(trading_engine.get_positions())}")
    
    except Exception as e:
        logger.error(f"Error: {e}")

async def example_6_ai_vision():
    """Example 6: AI Vision Analysis (requires API key)"""
    logger.info("\n" + "="*60)
    logger.info("EXAMPLE 6: AI Vision Analysis")
    logger.info("="*60)
    
    if not settings.claude_api_key:
        logger.warning("Claude API key not set, skipping this example")
        return
    
    try:
        ai_analyzer = AIVisionAnalyzer(api_key=settings.claude_api_key)
        logger.info(f"AI Analyzer initialized with model: {ai_analyzer.model}")
        logger.info("Ready for chart analysis")
        logger.info("(Requires actual chart image to analyze)")
    
    except Exception as e:
        logger.error(f"Error: {e}")

async def main():
    """Run all examples"""
    logger.info("Solana Memecoin Sniper Bot - Examples")
    
    await example_1_check_wallet()
    await example_2_technical_analysis()
    await example_3_chart_generation()
    await example_4_jupiter_api()
    await example_5_trading_engine()
    await example_6_ai_vision()
    
    logger.info("\n" + "="*60)
    logger.info("Examples completed!")
    logger.info("="*60)

if __name__ == "__main__":
    asyncio.run(main())
