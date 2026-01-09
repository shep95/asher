#!/usr/bin/env python3
"""
Dashboard script to monitor bot status in real-time
"""

import asyncio
import sys
import os
import json
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.settings import settings
from modules.logger import setup_logger
from modules.solana_client import SolanaClient
from modules.trading_engine import TradingEngine
from modules.jupiter_swap import JupiterSwap

logger = setup_logger("dashboard")

async def show_dashboard():
    """Display real-time dashboard"""
    
    try:
        # Initialize clients
        solana_client = SolanaClient(
            rpc_url=settings.solana_rpc_url,
            private_key=settings.private_key
        )
        
        jupiter = JupiterSwap()
        
        trading_engine = TradingEngine(
            solana_client=solana_client,
            jupiter=jupiter,
            max_buy_amount_sol=settings.max_buy_amount_sol,
            profit_target_percent=settings.profit_target_percent,
            stop_loss_percent=settings.stop_loss_percent
        )
        
        # Display dashboard
        while True:
            os.system('clear' if os.name == 'posix' else 'cls')
            
            balance = solana_client.get_balance()
            positions = trading_engine.get_positions()
            open_positions = trading_engine.get_open_positions()
            
            print("=" * 70)
            print("MEMECOIN SNIPER BOT DASHBOARD")
            print("=" * 70)
            print(f"\nTimestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            
            # Wallet Info
            print(f"\n📊 WALLET INFO")
            print(f"  Address: {solana_client.public_key}")
            print(f"  Balance: {balance:.4f} SOL")
            
            # Settings
            print(f"\n⚙️  SETTINGS")
            print(f"  Max Buy: {settings.max_buy_amount_sol} SOL")
            print(f"  Profit Target: {settings.profit_target_percent}%")
            print(f"  Stop Loss: {settings.stop_loss_percent}%")
            print(f"  Check Interval: {settings.check_interval_seconds}s")
            
            # Positions
            print(f"\n💼 POSITIONS ({len(open_positions)} open, {len(positions)} total)")
            
            if open_positions:
                print(f"\n  Open Positions:")
                for mint, pos in open_positions.items():
                    entry = pos.get('entry_price', 0)
                    target = pos.get('profit_target', 0)
                    stop = pos.get('stop_loss', 0)
                    amount = pos.get('amount_sol', 0)
                    
                    print(f"\n    Token: {mint[:8]}...")
                    print(f"      Entry: ${entry:.6f}")
                    print(f"      Target: ${target:.6f}")
                    print(f"      Stop Loss: ${stop:.6f}")
                    print(f"      Amount: {amount} SOL")
            else:
                print(f"  No open positions")
            
            if len(positions) > len(open_positions):
                print(f"\n  Closed Positions:")
                for mint, pos in positions.items():
                    if pos.get('status') == 'closed':
                        pnl = pos.get('profit_loss_percent', 0)
                        status_emoji = "📈" if pnl > 0 else "📉"
                        print(f"    {status_emoji} {mint[:8]}... PnL: {pnl:+.2f}%")
            
            print(f"\n" + "=" * 70)
            print("Press Ctrl+C to exit | Updating in 10s...")
            print("=" * 70)
            
            await asyncio.sleep(10)
    
    except KeyboardInterrupt:
        print("\nDashboard closed")
    except Exception as e:
        logger.error(f"Dashboard error: {e}")

if __name__ == "__main__":
    asyncio.run(show_dashboard())
