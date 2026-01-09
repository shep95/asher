import asyncio
from typing import Optional, Dict
from datetime import datetime
from modules.logger import setup_logger
from modules.solana_client import SolanaClient
from modules.jupiter_swap import JupiterSwap

logger = setup_logger(__name__)

class TradingEngine:
    """Handle buy/sell execution and position management"""
    
    def __init__(
        self,
        solana_client: SolanaClient,
        jupiter: JupiterSwap,
        max_buy_amount_sol: float,
        profit_target_percent: float,
        stop_loss_percent: float
    ):
        self.solana_client = solana_client
        self.jupiter = jupiter
        self.max_buy_amount_sol = max_buy_amount_sol
        self.profit_target_percent = profit_target_percent
        self.stop_loss_percent = stop_loss_percent
        self.positions = {}
    
    async def execute_buy(
        self,
        token_mint: str,
        amount_sol: float,
        current_price: float,
        ai_analysis: Optional[Dict] = None
    ) -> Optional[Dict]:
        """Execute a buy order"""
        try:
            # Cap the buy amount
            amount_sol = min(amount_sol, self.max_buy_amount_sol)
            
            logger.info(f"Executing BUY: {amount_sol} SOL of token {token_mint}")
            logger.info(f"Entry price: ${current_price}")
            
            if ai_analysis:
                logger.info(f"AI Confidence: {ai_analysis.get('confidence', 'N/A')}%")
                logger.info(f"AI Recommendation: {ai_analysis.get('recommendation', 'N/A')}")
            
            # Get quote for swap
            amount_lamports = int(amount_sol * 1e9)  # SOL to lamports
            sol_mint = "So11111111111111111111111111111111111111112"
            
            quote = await self.jupiter.get_quote(
                input_mint=sol_mint,
                output_mint=token_mint,
                amount=amount_lamports
            )
            
            if not quote:
                logger.error("Failed to get quote for buy")
                return None
            
            # Get swap instructions
            swap_instructions = await self.jupiter.get_swap_instructions(
                quote=quote,
                user_public_key=str(self.solana_client.public_key)
            )
            
            if not swap_instructions:
                logger.error("Failed to get swap instructions")
                return None
            
            # Store position
            position = {
                "token_mint": token_mint,
                "entry_price": current_price,
                "amount_sol": amount_sol,
                "entry_time": datetime.utcnow(),
                "status": "open",
                "ai_analysis": ai_analysis,
                "profit_target": current_price * (1 + self.profit_target_percent / 100),
                "stop_loss": current_price * (1 - self.stop_loss_percent / 100)
            }
            
            self.positions[token_mint] = position
            
            logger.info(f"Position opened for {token_mint}")
            logger.info(f"Profit Target: ${position['profit_target']:.6f}")
            logger.info(f"Stop Loss: ${position['stop_loss']:.6f}")
            
            return {
                "status": "success",
                "position": position,
                "quote": quote
            }
        
        except Exception as e:
            logger.error(f"Error executing buy: {e}")
            return None
    
    async def execute_sell(
        self,
        token_mint: str,
        current_price: float,
        reason: str = "manual"
    ) -> Optional[Dict]:
        """Execute a sell order"""
        try:
            if token_mint not in self.positions:
                logger.warning(f"No position found for {token_mint}")
                return None
            
            position = self.positions[token_mint]
            entry_price = position["entry_price"]
            profit_loss = ((current_price - entry_price) / entry_price) * 100
            
            logger.info(f"Executing SELL for {token_mint}")
            logger.info(f"Exit price: ${current_price}")
            logger.info(f"Profit/Loss: {profit_loss:.2f}%")
            logger.info(f"Reason: {reason}")
            
            # Update position
            position["status"] = "closed"
            position["exit_price"] = current_price
            position["exit_time"] = datetime.utcnow()
            position["profit_loss_percent"] = profit_loss
            position["exit_reason"] = reason
            
            return {
                "status": "success",
                "position": position,
                "profit_loss_percent": profit_loss
            }
        
        except Exception as e:
            logger.error(f"Error executing sell: {e}")
            return None
    
    def check_position_targets(self, token_mint: str, current_price: float) -> Optional[str]:
        """Check if position hit profit target or stop loss"""
        if token_mint not in self.positions:
            return None
        
        position = self.positions[token_mint]
        
        if position["status"] != "open":
            return None
        
        # Check profit target
        if current_price >= position["profit_target"]:
            logger.info(f"Profit target hit for {token_mint}!")
            return "profit_target"
        
        # Check stop loss
        if current_price <= position["stop_loss"]:
            logger.warning(f"Stop loss hit for {token_mint}!")
            return "stop_loss"
        
        return None
    
    def get_positions(self) -> Dict:
        """Get all positions"""
        return self.positions
    
    def get_open_positions(self) -> Dict:
        """Get open positions only"""
        return {k: v for k, v in self.positions.items() if v["status"] == "open"}
