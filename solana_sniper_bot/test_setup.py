#!/usr/bin/env python3
"""
Quick testing script to validate bot setup
"""

import asyncio
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.settings import settings
from modules.logger import setup_logger
from modules.solana_client import SolanaClient
from modules.jupiter_swap import JupiterSwap
from modules.technical_analysis import TechnicalAnalyzer

logger = setup_logger("test_bot")

async def test_setup():
    """Test all bot components"""
    
    logger.info("=" * 60)
    logger.info("Testing Solana Sniper Bot Setup")
    logger.info("=" * 60)
    
    # Test 1: Check environment
    logger.info("\n[1] Checking Environment Variables...")
    required_keys = ['PRIVATE_KEY', 'AXIOM_API_KEY', 'CLAUDE_API_KEY']
    for key in required_keys:
        value = os.getenv(key, "")
        status = "✅" if value else "❌"
        logger.info(f"  {status} {key}: {'SET' if value else 'MISSING'}")
    
    # Test 2: Test Solana Client
    logger.info("\n[2] Testing Solana Client...")
    try:
        client = SolanaClient(
            rpc_url=settings.solana_rpc_url,
            private_key=settings.private_key
        )
        balance = client.get_balance()
        logger.info(f"  ✅ Wallet: {client.public_key}")
        logger.info(f"  ✅ Balance: {balance} SOL")
    except Exception as e:
        logger.error(f"  ❌ Error: {e}")
    
    # Test 3: Test Jupiter API
    logger.info("\n[3] Testing Jupiter DEX API...")
    try:
        jupiter = JupiterSwap()
        logger.info(f"  ✅ Jupiter API initialized")
        logger.info(f"  ✅ Base URL: {jupiter.base_url}")
    except Exception as e:
        logger.error(f"  ❌ Error: {e}")
    
    # Test 4: Test Technical Analysis
    logger.info("\n[4] Testing Technical Analysis...")
    try:
        # Create sample price data
        import numpy as np
        prices = list(np.linspace(100, 110, 200) + np.random.normal(0, 1, 200))
        
        signal = TechnicalAnalyzer.get_signal(prices)
        if signal:
            logger.info(f"  ✅ Signal calculation successful")
            logger.info(f"     Current Price: ${signal['current_price']:.2f}")
            logger.info(f"     EMA 50: ${signal['ema_50']:.2f}")
            logger.info(f"     EMA 200: ${signal['ema_200']:.2f}")
            logger.info(f"     Bullish: {signal['bullish']}")
        else:
            logger.error(f"  ❌ Failed to calculate signal")
    except Exception as e:
        logger.error(f"  ❌ Error: {e}")
    
    # Test 5: Check settings
    logger.info("\n[5] Trading Settings...")
    logger.info(f"  Min Liquidity: ${settings.min_liquidity_usd}")
    logger.info(f"  Max Buy Amount: {settings.max_buy_amount_sol} SOL")
    logger.info(f"  Profit Target: {settings.profit_target_percent}%")
    logger.info(f"  Stop Loss: {settings.stop_loss_percent}%")
    logger.info(f"  Check Interval: {settings.check_interval_seconds}s")
    
    logger.info("\n" + "=" * 60)
    logger.info("Setup Test Complete!")
    logger.info("=" * 60)

if __name__ == "__main__":
    asyncio.run(test_setup())
