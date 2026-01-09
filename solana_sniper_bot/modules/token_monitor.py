import httpx
import asyncio
from datetime import datetime, timedelta
from typing import List, Optional, Dict
from modules.logger import setup_logger

logger = setup_logger(__name__)

# =============================================================================
# 🎯 ASHER'S FILTER SETTINGS (Anti-Rug Protection)
# =============================================================================

FILTER_SETTINGS = {
    "protocols": {
        # ✅ ENABLED (Trusted Platforms)
        "pump": True,           # Pump.fun
        "pumpAmm": True,        # Pump AMM
        "bonk": True,           # Bonk ecosystem
        "moonshot": True,       # Moonshot
        "raydium": True,        # Raydium (major DEX)
        "orca": True,           # Orca
        
        # ❌ DISABLED (Riskier)
        "unknown": False
    },
    "filters": {
        # 💰 LIQUIDITY - Min $8,000
        "liquidity": {"min": 8000, "max": None},
        # 📊 VOLUME - Min $5,000  
        "volume": {"min": 5000, "max": None},
        # 💎 MARKET CAP - $10K to $10M
        "marketCap": {"min": 10000, "max": 10000000},
        # 🔄 TRANSACTIONS - Min 80
        "txns": {"min": 80, "max": None}
    }
}


class TokenMonitor:
    """
    Monitor trending Solana meme coins using DexScreener API
    
    DexScreener is FREE and requires NO API KEY!
    
    Features:
    - Real-time trending tokens
    - Anti-rug pull filters
    - Liquidity/Volume/MarketCap checks
    """
    
    def __init__(self, axiom_api_key: str = "", axiom_api_url: str = ""):
        # DexScreener endpoints (FREE, no API key needed!)
        self.dexscreener_url = "https://api.dexscreener.com/latest/dex"
        self.tracked_tokens = {}
        self.filters = FILTER_SETTINGS
        self.seen_tokens = set()  # Track already analyzed tokens
        
        logger.info("📊 Token Monitor initialized with DexScreener (FREE API)")
        logger.info(f"   Min Liquidity: ${self.filters['filters']['liquidity']['min']}")
        logger.info(f"   Min Volume: ${self.filters['filters']['volume']['min']}")
        logger.info(f"   Market Cap: ${self.filters['filters']['marketCap']['min']} - ${self.filters['filters']['marketCap']['max']}")
        logger.info(f"   Min Transactions: {self.filters['filters']['txns']['min']}")
    
    async def get_new_tokens(
        self,
        min_age_seconds: int = 0,
        max_age_seconds: int = 300,
        min_liquidity_usd: float = None
    ) -> List[Dict]:
        """
        Get trending Solana tokens from DexScreener
        
        Uses free DexScreener API - no key required!
        """
        if min_liquidity_usd is None:
            min_liquidity_usd = self.filters["filters"]["liquidity"]["min"]
            
        try:
            async with httpx.AsyncClient() as client:
                # Get trending Solana tokens
                response = await asyncio.wait_for(
                    client.get(
                        f"{self.dexscreener_url}/search",
                        params={"q": "solana"},  # Search Solana tokens
                        timeout=30
                    ),
                    timeout=30
                )
                
                if response.status_code == 200:
                    data = response.json()
                    pairs = data.get("pairs", [])
                    
                    # Filter for Solana only
                    solana_pairs = [p for p in pairs if p.get("chainId") == "solana"]
                    
                    # Apply our filters
                    validated_tokens = []
                    for pair in solana_pairs:
                        token = self._parse_dexscreener_pair(pair)
                        if token and self.validate_token(token):
                            # Skip if we've already seen this token
                            mint = token.get("mint")
                            if mint not in self.seen_tokens:
                                validated_tokens.append(token)
                    
                    logger.info(f"✅ Found {len(validated_tokens)} tokens passing filters")
                    return validated_tokens
                else:
                    logger.warning(f"DexScreener returned status {response.status_code}")
                    
        except asyncio.TimeoutError:
            logger.error("DexScreener request timed out")
        except Exception as e:
            logger.error(f"Error fetching tokens: {e}")
        
        # Fallback: try getting boosted/trending tokens
        return await self._get_trending_tokens()
    
    async def _get_trending_tokens(self) -> List[Dict]:
        """Get trending/boosted Solana tokens"""
        try:
            async with httpx.AsyncClient() as client:
                # Try the token boosts endpoint
                response = await client.get(
                    "https://api.dexscreener.com/token-boosts/top/v1",
                    timeout=30
                )
                
                if response.status_code == 200:
                    tokens = response.json()
                    
                    validated = []
                    for token_data in tokens[:50]:  # Check top 50
                        if token_data.get("chainId") == "solana":
                            # Get full pair data
                            mint = token_data.get("tokenAddress")
                            if mint:
                                pair_data = await self._get_pair_by_token(mint)
                                if pair_data:
                                    token = self._parse_dexscreener_pair(pair_data)
                                    if token and self.validate_token(token):
                                        if token["mint"] not in self.seen_tokens:
                                            validated.append(token)
                    
                    return validated
                    
        except Exception as e:
            logger.error(f"Error getting trending tokens: {e}")
        
        return []
    
    async def _get_pair_by_token(self, mint: str) -> Optional[Dict]:
        """Get pair data for a specific token"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.dexscreener_url}/tokens/{mint}",
                    timeout=15
                )
                if response.status_code == 200:
                    data = response.json()
                    pairs = data.get("pairs", [])
                    if pairs:
                        # Return the highest liquidity pair
                        return max(pairs, key=lambda p: float(p.get("liquidity", {}).get("usd", 0) or 0))
        except Exception as e:
            logger.debug(f"Error getting pair for {mint}: {e}")
        return None
    
    def _parse_dexscreener_pair(self, pair: Dict) -> Optional[Dict]:
        """Parse DexScreener pair data into our token format"""
        try:
            base_token = pair.get("baseToken", {})
            
            return {
                "mint": base_token.get("address"),
                "name": base_token.get("name", "Unknown"),
                "symbol": base_token.get("symbol", "???"),
                "liquidity_usd": float(pair.get("liquidity", {}).get("usd", 0) or 0),
                "volume_usd": float(pair.get("volume", {}).get("h24", 0) or 0),
                "market_cap": float(pair.get("fdv", 0) or pair.get("marketCap", 0) or 0),
                "txns": int(pair.get("txns", {}).get("h24", {}).get("buys", 0) or 0) + 
                        int(pair.get("txns", {}).get("h24", {}).get("sells", 0) or 0),
                "price_usd": float(pair.get("priceUsd", 0) or 0),
                "price_change_24h": float(pair.get("priceChange", {}).get("h24", 0) or 0),
                "pair_address": pair.get("pairAddress"),
                "dex": pair.get("dexId", "unknown"),
                "created_at": pair.get("pairCreatedAt"),
                "url": pair.get("url")
            }
        except Exception as e:
            logger.debug(f"Error parsing pair: {e}")
            return None
    
    def validate_token(self, token: Dict) -> bool:
        """Validate token against anti-rug criteria"""
        try:
            liquidity = token.get("liquidity_usd", 0)
            volume = token.get("volume_usd", 0)
            market_cap = token.get("market_cap", 0)
            txns = token.get("txns", 0)
            
            # Check liquidity
            min_liq = self.filters["filters"]["liquidity"]["min"]
            if min_liq and liquidity < min_liq:
                logger.debug(f"Token rejected: liquidity ${liquidity:.0f} < ${min_liq}")
                return False
            
            # Check volume
            min_vol = self.filters["filters"]["volume"]["min"]
            if min_vol and volume < min_vol:
                logger.debug(f"Token rejected: volume ${volume:.0f} < ${min_vol}")
                return False
            
            # Check market cap range
            min_mc = self.filters["filters"]["marketCap"]["min"]
            max_mc = self.filters["filters"]["marketCap"]["max"]
            if min_mc and market_cap < min_mc:
                logger.debug(f"Token rejected: mcap ${market_cap:.0f} < ${min_mc}")
                return False
            if max_mc and market_cap > max_mc:
                logger.debug(f"Token rejected: mcap ${market_cap:.0f} > ${max_mc}")
                return False
            
            # Check transactions
            min_txns = self.filters["filters"]["txns"]["min"]
            if min_txns and txns < min_txns:
                logger.debug(f"Token rejected: txns {txns} < {min_txns}")
                return False
            
            # Rug pull warnings (don't reject, just log)
            if market_cap > 0 and liquidity / market_cap < 0.01:
                logger.warning(f"⚠️ Low liquidity ratio for {token.get('symbol')}")
            
            if liquidity > 0 and volume / liquidity > 100:
                logger.warning(f"⚠️ Possible wash trading for {token.get('symbol')}")
            
            return True
            
        except Exception as e:
            logger.error(f"Error validating token: {e}")
            return False
    
    async def get_token_chart_data(self, mint: str, timeframe: str = "5m") -> Optional[Dict]:
        """Get token chart/price data from DexScreener"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.dexscreener_url}/tokens/{mint}",
                    timeout=30
                )
                
                if response.status_code == 200:
                    data = response.json()
                    pairs = data.get("pairs", [])
                    
                    if pairs:
                        # Get the main pair (highest liquidity)
                        main_pair = max(pairs, key=lambda p: float(p.get("liquidity", {}).get("usd", 0) or 0))
                        
                        # Build candle-like data from price history
                        # DexScreener doesn't give raw candles, so we simulate from current data
                        price = float(main_pair.get("priceUsd", 0) or 0)
                        
                        # Create synthetic candles based on price changes
                        candles = self._generate_synthetic_candles(main_pair)
                        
                        return {
                            "candles": candles,
                            "current_price": price,
                            "pair": main_pair
                        }
                        
        except Exception as e:
            logger.error(f"Error getting chart data: {e}")
        return None
    
    def _generate_synthetic_candles(self, pair: Dict) -> List[Dict]:
        """Generate synthetic price candles from DexScreener data"""
        try:
            price = float(pair.get("priceUsd", 0) or 0)
            if price == 0:
                return []
            
            # Get price changes
            changes = pair.get("priceChange", {})
            change_5m = float(changes.get("m5", 0) or 0) / 100
            change_1h = float(changes.get("h1", 0) or 0) / 100
            change_6h = float(changes.get("h6", 0) or 0) / 100
            change_24h = float(changes.get("h24", 0) or 0) / 100
            
            # Build price history (most recent first, then older)
            candles = []
            
            # Current price
            candles.append({"close": price, "high": price * 1.01, "low": price * 0.99, "open": price})
            
            # 5 min ago
            price_5m = price / (1 + change_5m) if change_5m != -1 else price
            candles.append({"close": price_5m, "high": price_5m * 1.01, "low": price_5m * 0.99, "open": price_5m})
            
            # Interpolate between 5m and 1h (create ~12 candles)
            price_1h = price / (1 + change_1h) if change_1h != -1 else price
            for i in range(10):
                interp = price_5m + (price_1h - price_5m) * (i / 10)
                candles.append({"close": interp, "high": interp * 1.01, "low": interp * 0.99, "open": interp})
            
            # Interpolate between 1h and 6h
            price_6h = price / (1 + change_6h) if change_6h != -1 else price
            for i in range(50):
                interp = price_1h + (price_6h - price_1h) * (i / 50)
                candles.append({"close": interp, "high": interp * 1.01, "low": interp * 0.99, "open": interp})
            
            # Interpolate between 6h and 24h
            price_24h = price / (1 + change_24h) if change_24h != -1 else price
            for i in range(150):
                interp = price_6h + (price_24h - price_6h) * (i / 150)
                candles.append({"close": interp, "high": interp * 1.01, "low": interp * 0.99, "open": interp})
            
            # Reverse so oldest is first (for EMA calculation)
            candles.reverse()
            
            return candles
            
        except Exception as e:
            logger.error(f"Error generating candles: {e}")
            return []
    
    async def check_token_safety(self, mint: str) -> Dict:
        """Basic safety check for a token"""
        safety = {"score": 100, "warnings": [], "passed": True}
        
        pair_data = await self._get_pair_by_token(mint)
        if not pair_data:
            safety["score"] = 50
            safety["warnings"].append("Could not fetch token data")
            safety["passed"] = False
            return safety
        
        # Check liquidity
        liquidity = float(pair_data.get("liquidity", {}).get("usd", 0) or 0)
        if liquidity < 5000:
            safety["score"] -= 30
            safety["warnings"].append(f"Low liquidity: ${liquidity:.0f}")
        
        # Check if price crashed
        price_change = float(pair_data.get("priceChange", {}).get("h24", 0) or 0)
        if price_change < -50:
            safety["score"] -= 20
            safety["warnings"].append(f"Price crashed: {price_change:.0f}% in 24h")
        
        safety["passed"] = safety["score"] >= 60
        return safety
    
    def add_tracked_token(self, mint: str, buy_price: float, token_data: Dict = None):
        """Add token to tracking list"""
        self.tracked_tokens[mint] = {
            "buy_price": buy_price,
            "timestamp": datetime.utcnow(),
            "status": "holding",
            "data": token_data
        }
        self.seen_tokens.add(mint)
        logger.info(f"📈 Tracking token {mint} at ${buy_price}")
    
    def update_token_status(self, mint: str, status: str):
        """Update token status"""
        if mint in self.tracked_tokens:
            self.tracked_tokens[mint]["status"] = status
    
    def get_tracked_tokens(self) -> Dict:
        """Get all tracked tokens"""
        return self.tracked_tokens
    
    def mark_as_seen(self, mint: str):
        """Mark token as already analyzed"""
        self.seen_tokens.add(mint)
