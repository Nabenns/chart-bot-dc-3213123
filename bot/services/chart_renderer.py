import mplfinance as mpf
import pandas as pd
import os

class ChartRenderer:
    # Custom Style
    MC_STYLE = mpf.make_mpf_style(
        base_mpf_style='nightclouds',
        marketcolors=mpf.make_marketcolors(
            up='#2ebd85', down='#f6465d',  # Binance-like colors
            edge={'up': '#2ebd85', 'down': '#f6465d'},
            wick={'up': '#2ebd85', 'down': '#f6465d'},
            volume={'up': '#2ebd85', 'down': '#f6465d'}
        ),
        rc={
            'font.size': 14,
            'axes.labelsize': 12,
            'axes.titlesize': 16,
            'axes.grid': True,
            'grid.alpha': 0.2,
            'grid.color': '#444444',
            'figure.facecolor': '#1e1e1e',
            'axes.facecolor': '#1e1e1e'
        }
    )
    OUTPUT_DIR = "assets/charts"

    @staticmethod
    def generate_chart(df: pd.DataFrame, symbol: str, interval: str) -> str:
        """
        Generate candlestick chart and save as PNG.
        Returns the path to the generated image.
        """
        if not os.path.exists(ChartRenderer.OUTPUT_DIR):
            os.makedirs(ChartRenderer.OUTPUT_DIR)
            
        filename = f"{ChartRenderer.OUTPUT_DIR}/{symbol}_{interval}_{pd.Timestamp.now().timestamp()}.png"
        
        # Add Moving Averages
        mav = (13, 21)
        
        # Custom plot settings
        kwargs = dict(
            type='candle',
            volume=True,
            style=ChartRenderer.MC_STYLE,
            title=f"\n{symbol} - {interval} (BenssHelpTools)",
            ylabel='Price',
            ylabel_lower='Volume',
            savefig=dict(fname=filename, dpi=120, bbox_inches='tight', pad_inches=0.2, facecolor='#1e1e1e'),
            figratio=(16, 9),
            figscale=1.5,
            mav=mav,
            tight_layout=True,
            datetime_format='%H:%M',
            xrotation=0
        )
        
        try:
            mpf.plot(df, **kwargs)
            return filename
        except Exception as e:
            print(f"Error rendering chart: {e}")
            return None
