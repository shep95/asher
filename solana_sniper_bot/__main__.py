"""
Solana Memecoin Sniper Bot
Auto-trading bot that uses AI vision + technical analysis to snipe new meme coins
"""

import asyncio
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from bot import MemeoinSniperBot, main

if __name__ == "__main__":
    asyncio.run(main())
