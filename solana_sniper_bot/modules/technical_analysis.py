import pandas as pd
import numpy as np
from typing import Optional, Tuple, List
from modules.logger import setup_logger

logger = setup_logger(__name__)

class TechnicalAnalyzer:
    """Technical analysis using EMA 50 and EMA 200"""
    
    @staticmethod
    def calculate_ema(prices: List[float], period: int) -> List[float]:
        """Calculate Exponential Moving Average"""
        if len(prices) < period:
            logger.warning(f"Not enough data for EMA {period}: {len(prices)} < {period}")
            return []
        
        df = pd.Series(prices)
        ema = df.ewm(span=period, adjust=False).mean()
        return ema.tolist()
    
    @staticmethod
    def calculate_ema_50_200(prices: List[float]) -> Tuple[Optional[List[float]], Optional[List[float]]]:
        """Calculate both EMA 50 and EMA 200"""
        if len(prices) < 200:
            logger.warning(f"Insufficient data for EMA calculation: {len(prices)} < 200")
            return None, None
        
        ema_50 = TechnicalAnalyzer.calculate_ema(prices, 50)
        ema_200 = TechnicalAnalyzer.calculate_ema(prices, 200)
        
        return ema_50, ema_200
    
    @staticmethod
    def get_signal(prices: List[float]) -> Optional[dict]:
        """
        Get trading signal based on EMA 50 and EMA 200
        
        Buy Signal: EMA 50 crosses above EMA 200 (Golden Cross)
        Sell Signal: EMA 50 crosses below EMA 200 (Death Cross)
        """
        if len(prices) < 200:
            return None
        
        ema_50, ema_200 = TechnicalAnalyzer.calculate_ema_50_200(prices)
        
        if ema_50 is None or ema_200 is None:
            return None
        
        current_price = prices[-1]
        prev_price = prices[-2] if len(prices) > 1 else current_price
        
        ema_50_current = ema_50[-1]
        ema_50_prev = ema_50[-2] if len(ema_50) > 1 else ema_50_current
        
        ema_200_current = ema_200[-1]
        ema_200_prev = ema_200[-2] if len(ema_200) > 1 else ema_200_current
        
        # Check for golden cross (buy signal)
        golden_cross = ema_50_prev <= ema_200_prev and ema_50_current > ema_200_current
        
        # Check for death cross (sell signal)
        death_cross = ema_50_prev >= ema_200_prev and ema_50_current < ema_200_current
        
        # Current trend
        bullish = ema_50_current > ema_200_current
        
        return {
            "current_price": current_price,
            "ema_50": ema_50_current,
            "ema_200": ema_200_current,
            "golden_cross": golden_cross,
            "death_cross": death_cross,
            "bullish": bullish,
            "ema_distance_percent": ((ema_50_current - ema_200_current) / ema_200_current) * 100
        }
    
    @staticmethod
    def analyze_trend_strength(prices: List[float], period: int = 20) -> dict:
        """Analyze trend strength"""
        if len(prices) < period:
            return {"strength": 0}
        
        recent_prices = prices[-period:]
        gains = 0
        losses = 0
        
        for i in range(1, len(recent_prices)):
            change = recent_prices[i] - recent_prices[i-1]
            if change > 0:
                gains += change
            else:
                losses += abs(change)
        
        rs = gains / losses if losses > 0 else 0
        rsi = 100 - (100 / (1 + rs)) if rs >= 0 else 0
        
        return {
            "strength": rsi,
            "trend": "strong_up" if rsi > 70 else "up" if rsi > 50 else "down" if rsi < 30 else "strong_down"
        }
    
    @staticmethod
    def calculate_volatility(prices: List[float], period: int = 20) -> float:
        """Calculate price volatility (standard deviation)"""
        if len(prices) < period:
            return 0.0
        
        recent_prices = prices[-period:]
        returns = np.diff(recent_prices) / recent_prices[:-1]
        volatility = np.std(returns) * 100
        
        return volatility
