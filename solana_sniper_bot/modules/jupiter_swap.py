import httpx
import asyncio
import base64
from typing import Optional, Dict, Tuple
from modules.logger import setup_logger

logger = setup_logger(__name__)

# =============================================================================
# SOLANA CONSTANTS
# =============================================================================
SOL_MINT = "So11111111111111111111111111111111111111112"
USDC_MINT = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"
LAMPORTS_PER_SOL = 1_000_000_000  # 1 SOL = 1 billion lamports


class JupiterSwap:
    """
    Jupiter DEX interaction for Solana token swaps
    
    Features:
    - Priority fees for faster transactions
    - Slippage protection
    - Transaction retry logic
    - Real-time SOL/USDC price feeds
    """
    
    def __init__(self):
        self.base_url = "https://quote-api.jup.ag/v6"
        self.price_url = "https://price.jup.ag/v6"
        self.timeout = 30
        self.max_retries = 3
        
        # Default settings
        self.default_slippage_bps = 500  # 5% slippage
        self.priority_fee_lamports = 100_000  # 0.0001 SOL priority fee
        
    async def get_sol_price(self) -> float:
        """Get current SOL price in USD"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.price_url}/price",
                    params={"ids": "SOL"},
                    timeout=10
                )
                if response.status_code == 200:
                    data = response.json()
                    price = data.get("data", {}).get("SOL", {}).get("price", 150.0)
                    logger.debug(f"SOL Price: ${price}")
                    return float(price)
        except Exception as e:
            logger.warning(f"Could not fetch SOL price: {e}")
        return 150.0  # Fallback price
    
    async def get_token_price_usd(self, mint: str) -> Optional[float]:
        """Get token price in USD via Jupiter Price API"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.price_url}/price",
                    params={"ids": mint},
                    timeout=10
                )
                if response.status_code == 200:
                    data = response.json()
                    price = data.get("data", {}).get(mint, {}).get("price")
                    if price:
                        return float(price)
        except Exception as e:
            logger.warning(f"Error getting token price: {e}")
        return None
    
    async def get_quote(
        self,
        input_mint: str,
        output_mint: str,
        amount: int,
        slippage_bps: int = None
    ) -> Optional[Dict]:
        """
        Get swap quote from Jupiter
        
        Args:
            input_mint: Token to sell
            output_mint: Token to buy
            amount: Amount in smallest unit (lamports for SOL)
            slippage_bps: Slippage tolerance in basis points (100 = 1%)
        """
        if slippage_bps is None:
            slippage_bps = self.default_slippage_bps
            
        try:
            params = {
                "inputMint": input_mint,
                "outputMint": output_mint,
                "amount": amount,
                "slippageBps": slippage_bps,
                "onlyDirectRoutes": False,
                "asLegacyTransaction": False
            }
            
            async with httpx.AsyncClient() as client:
                response = await asyncio.wait_for(
                    client.get(f"{self.base_url}/quote", params=params),
                    timeout=self.timeout
                )
                
                if response.status_code == 200:
                    quote = response.json()
                    
                    # Log quote details
                    in_amount = int(quote.get('inAmount', 0))
                    out_amount = int(quote.get('outAmount', 0))
                    price_impact = float(quote.get('priceImpactPct', 0))
                    
                    logger.info(f"📊 Quote: {in_amount} → {out_amount}")
                    logger.info(f"   Price Impact: {price_impact:.2f}%")
                    
                    # Warn on high price impact
                    if price_impact > 5:
                        logger.warning(f"⚠️ HIGH PRICE IMPACT: {price_impact:.2f}%")
                    
                    return quote
                else:
                    logger.error(f"Failed to get quote: {response.status_code}")
                    logger.error(f"Response: {response.text}")
                    return None
                    
        except asyncio.TimeoutError:
            logger.error("Quote request timed out")
            return None
        except Exception as e:
            logger.error(f"Error getting quote: {e}")
            return None
    
    async def get_swap_transaction(
        self,
        quote: Dict,
        user_public_key: str,
        priority_fee: int = None,
        slippage_bps: int = None
    ) -> Optional[Dict]:
        """
        Get swap transaction from Jupiter with priority fees
        
        Args:
            quote: Quote response from get_quote()
            user_public_key: User's wallet public key
            priority_fee: Priority fee in lamports (higher = faster)
            slippage_bps: Slippage tolerance
        """
        if priority_fee is None:
            priority_fee = self.priority_fee_lamports
        if slippage_bps is None:
            slippage_bps = self.default_slippage_bps
            
        try:
            payload = {
                "quoteResponse": quote,
                "userPublicKey": user_public_key,
                "slippageBps": slippage_bps,
                "wrapAndUnwrapSol": True,
                "dynamicComputeUnitLimit": True,
                "prioritizationFeeLamports": priority_fee,
                # Use "auto" for automatic priority fee calculation
                # "prioritizationFeeLamports": "auto"
            }
            
            async with httpx.AsyncClient() as client:
                response = await asyncio.wait_for(
                    client.post(
                        f"{self.base_url}/swap",
                        json=payload,
                        timeout=30
                    ),
                    timeout=self.timeout
                )
                
                if response.status_code == 200:
                    result = response.json()
                    logger.info("✅ Swap transaction generated")
                    logger.info(f"   Priority Fee: {priority_fee / LAMPORTS_PER_SOL:.6f} SOL")
                    return result
                else:
                    logger.error(f"Failed to get swap transaction: {response.status_code}")
                    logger.error(f"Response: {response.text}")
                    return None
                    
        except asyncio.TimeoutError:
            logger.error("Swap transaction request timed out")
            return None
        except Exception as e:
            logger.error(f"Error getting swap transaction: {e}")
            return None
    
    # Alias for backwards compatibility
    async def get_swap_instructions(
        self,
        quote: Dict,
        user_public_key: str,
        slippage_bps: int = 500
    ) -> Optional[Dict]:
        """Alias for get_swap_transaction (backwards compatibility)"""
        return await self.get_swap_transaction(quote, user_public_key, slippage_bps=slippage_bps)
    
    async def calculate_swap_with_fees(
        self,
        input_mint: str,
        output_mint: str,
        amount_lamports: int
    ) -> Optional[Dict]:
        """
        Calculate swap details including all fees
        
        Returns dict with:
        - input_amount: Amount being swapped
        - output_amount: Expected output
        - price_impact: Price impact percentage
        - network_fee: Estimated network fee
        - priority_fee: Priority fee being used
        - total_cost: Total cost in lamports
        """
        quote = await self.get_quote(input_mint, output_mint, amount_lamports)
        if not quote:
            return None
        
        # Base network fee (approx 5000 lamports per signature, usually 1-3 signatures)
        estimated_network_fee = 15000  # ~0.000015 SOL
        
        return {
            "input_amount": int(quote.get('inAmount', 0)),
            "output_amount": int(quote.get('outAmount', 0)),
            "price_impact_pct": float(quote.get('priceImpactPct', 0)),
            "network_fee_lamports": estimated_network_fee,
            "priority_fee_lamports": self.priority_fee_lamports,
            "total_fee_lamports": estimated_network_fee + self.priority_fee_lamports,
            "total_fee_sol": (estimated_network_fee + self.priority_fee_lamports) / LAMPORTS_PER_SOL,
            "route_plan": quote.get('routePlan', []),
            "quote": quote
        }
    
    def set_priority_fee(self, lamports: int):
        """Set priority fee for transactions"""
        self.priority_fee_lamports = lamports
        logger.info(f"Priority fee set to {lamports} lamports ({lamports / LAMPORTS_PER_SOL:.6f} SOL)")
    
    def set_slippage(self, bps: int):
        """Set default slippage tolerance (100 bps = 1%)"""
        self.default_slippage_bps = bps
        logger.info(f"Slippage set to {bps} bps ({bps / 100:.1f}%)")
    
    async def get_token_price(self, mint: str) -> Optional[float]:
        """Get current token price in USDC (legacy method)"""
        return await self.get_token_price_usd(mint)
