import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
import io
from typing import List, Optional, Dict
import numpy as np
from modules.logger import setup_logger

logger = setup_logger(__name__)

class ChartGenerator:
    """Generate price charts with EMA indicators"""
    
    @staticmethod
    def generate_chart(
        prices: List[float],
        ema_50: List[float],
        ema_200: List[float],
        token_name: str,
        timestamps: Optional[List[datetime]] = None
    ) -> Optional[bytes]:
        """
        Generate a chart with price and EMA indicators
        
        Returns: PNG image as bytes
        """
        try:
            if len(prices) < 50:
                logger.warning(f"Not enough data to generate chart: {len(prices)} < 50")
                return None
            
            # Create figure
            fig, ax = plt.subplots(figsize=(14, 8))
            
            # Prepare x-axis
            if timestamps:
                x = timestamps
            else:
                x = np.arange(len(prices))
            
            # Plot price
            ax.plot(x, prices, label="Price", color="white", linewidth=2, zorder=2)
            
            # Plot EMAs
            if ema_50:
                ax.plot(x[-len(ema_50):], ema_50, label="EMA 50", color="cyan", linewidth=2, alpha=0.8)
            
            if ema_200:
                ax.plot(x[-len(ema_200):], ema_200, label="EMA 200", color="orange", linewidth=2, alpha=0.8)
            
            # Fill area between EMAs
            if ema_50 and ema_200:
                min_len = min(len(ema_50), len(ema_200))
                ax.fill_between(
                    x[-min_len:],
                    ema_50[-min_len:],
                    ema_200[-min_len:],
                    alpha=0.2,
                    color="green" if ema_50[-1] > ema_200[-1] else "red"
                )
            
            # Styling
            ax.set_facecolor('#0a0e27')
            fig.patch.set_facecolor('#0a0e27')
            ax.grid(True, alpha=0.2, color='white')
            ax.set_title(f"{token_name} - Price Chart with EMAs", color='white', fontsize=16, fontweight='bold')
            ax.set_ylabel("Price (USD)", color='white', fontsize=12)
            ax.set_xlabel("Time", color='white', fontsize=12)
            
            # Customize tick labels
            ax.tick_params(colors='white')
            
            # Legend
            ax.legend(loc='upper left', facecolor='#1a1f3a', edgecolor='white', labelcolor='white')
            
            # Format x-axis if timestamps
            if timestamps:
                ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M'))
                plt.xticks(rotation=45)
            
            plt.tight_layout()
            
            # Convert to bytes
            buffer = io.BytesIO()
            plt.savefig(buffer, format='png', facecolor='#0a0e27', dpi=100)
            buffer.seek(0)
            plt.close()
            
            logger.info(f"Chart generated successfully for {token_name}")
            return buffer.getvalue()
        
        except Exception as e:
            logger.error(f"Error generating chart: {e}")
            return None
    
    @staticmethod
    def generate_quick_chart(prices: List[float], token_name: str) -> Optional[bytes]:
        """Generate a quick chart without EMA for speed"""
        try:
            fig, ax = plt.subplots(figsize=(12, 6))
            
            ax.plot(prices, label="Price", color="cyan", linewidth=2)
            
            ax.set_facecolor('#0a0e27')
            fig.patch.set_facecolor('#0a0e27')
            ax.grid(True, alpha=0.2)
            ax.set_title(f"{token_name}", color='white', fontsize=14)
            ax.tick_params(colors='white')
            ax.legend(labelcolor='white')
            
            plt.tight_layout()
            
            buffer = io.BytesIO()
            plt.savefig(buffer, format='png', facecolor='#0a0e27', dpi=80)
            buffer.seek(0)
            plt.close()
            
            return buffer.getvalue()
        except Exception as e:
            logger.error(f"Error generating quick chart: {e}")
            return None
