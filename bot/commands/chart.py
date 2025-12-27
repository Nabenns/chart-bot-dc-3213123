import discord
from discord.ext import commands
import os
import pandas as pd
from bot.services.binance_client import BinanceClient
from bot.services.chart_renderer import ChartRenderer
from bot.utils.formatter import Formatter

class Chart(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="chart")
    async def chart(self, ctx, symbol: str, interval: str = "15m"):
        """
        Generate a chart for a given symbol and timeframe.
        Usage: !chart <SYMBOL> <TF>
        Example: !chart BTC 15m
        """
        # Normalize inputs
        symbol = symbol.upper()
        if not symbol.endswith("USDT"):
            symbol += "USDT"
            
        # Map common timeframes to Binance format
        # Binance: 1m, 3m, 5m, 15m, 30m, 1h, 2h, 4h, 6h, 8h, 12h, 1d, 3d, 1w, 1M
        # If user inputs just number like '15', append 'm'
        if interval.isdigit():
            if int(interval) >= 60:
                 # simple heuristic, might need better mapping if user types '60' for 1h
                 pass 
            else:
                interval += "m"
        
        # Simple mapping for common aliases
        tf_map = {
            "1": "1m", "3": "3m", "5": "5m", "15": "15m", "30": "30m",
            "60": "1h", "120": "2h", "240": "4h", "D": "1d", "W": "1w", "M": "1M"
        }
        
        api_interval = tf_map.get(interval, interval)
        
        status_msg = await ctx.send(f"🔄 Generating chart for **{symbol}** ({api_interval})...")
        
        try:
            # Fetch data
            df = BinanceClient.get_kline(symbol, api_interval)
            
            if df is None or df.empty:
                await status_msg.edit(content=f"❌ Could not fetch data for **{symbol}**. Please check the symbol.")
                return

            # Get current price and calculate change
            current_price = df["close"].iloc[-1]
            open_price = df["open"].iloc[0]
            high_price = df["high"].max()
            low_price = df["low"].min()
            volume = df["volume"].sum()
            
            change_percent = ((current_price - open_price) / open_price) * 100
            color = 0x2ebd85 if change_percent >= 0 else 0xf6465d
            arrow = "📈" if change_percent >= 0 else "📉"
            
            # Generate chart
            image_path = ChartRenderer.generate_chart(df, symbol, api_interval)
            
            if not image_path:
                await status_msg.edit(content="❌ Error generating chart image.")
                return
                
            # Create embed
            file = discord.File(image_path, filename="chart.png")
            # Coin Logo
            coin_symbol = symbol.replace("USDT", "")
            icon_url = f"https://raw.githubusercontent.com/spothq/cryptocurrency-icons/master/128/color/{coin_symbol.lower()}.png"
            
            embed = discord.Embed(title=f"{symbol} Chart ({interval})", color=color)
            embed.set_thumbnail(url=icon_url)
            
            embed.add_field(name="💰 Price", value=f"**${Formatter.format_price(current_price)}**", inline=True)
            embed.add_field(name=f"{arrow} Change", value=f"**{change_percent:.2f}%**", inline=True)
            embed.add_field(name="📊 Volume", value=f"{Formatter.format_large_number(volume)}", inline=True)
            
            embed.add_field(name="High", value=f"${Formatter.format_price(high_price)}", inline=True)
            embed.add_field(name="Low", value=f"${Formatter.format_price(low_price)}", inline=True)
            embed.add_field(name="Time", value=f"<t:{int(pd.Timestamp.now().timestamp())}:f>", inline=True)
            
            embed.set_image(url="attachment://chart.png")
            embed.set_footer(text="BenssHelpTools • Data by Binance • MA(13, 21)")
            
            await ctx.send(file=file, embed=embed)
            await status_msg.delete()
            
            # Cleanup
            try:
                os.remove(image_path)
            except:
                pass
                
        except Exception as e:
            await status_msg.edit(content=f"❌ An error occurred: {str(e)}")

async def setup(bot):
    await bot.add_cog(Chart(bot))
