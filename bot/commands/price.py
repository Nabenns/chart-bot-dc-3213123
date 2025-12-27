import discord
from discord.ext import commands
from bot.services.binance_client import BinanceClient
from bot.utils.formatter import Formatter

class Price(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="price")
    async def price(self, ctx, symbol: str):
        """
        Get the current price for a symbol.
        Usage: !price <SYMBOL>
        Example: !price BTC
        """
        symbol = symbol.upper()
        if not symbol.endswith("USDT"):
            symbol += "USDT"
            
        try:
            ticker = BinanceClient.get_24hr_ticker(symbol)
            
            if ticker is None:
                await ctx.send(f"❌ Could not fetch data for **{symbol}**.")
                return
            
            price = float(ticker['lastPrice'])
            change_percent = float(ticker['priceChangePercent'])
            high = float(ticker['highPrice'])
            low = float(ticker['lowPrice'])
            volume = float(ticker['quoteVolume'])
            
            color = 0x2ebd85 if change_percent >= 0 else 0xf6465d
            arrow = "📈" if change_percent >= 0 else "📉"
            
            # Coin Logo
            coin_symbol = symbol.replace("USDT", "")
            icon_url = f"https://raw.githubusercontent.com/spothq/cryptocurrency-icons/master/128/color/{coin_symbol.lower()}.png"
            
            embed = discord.Embed(title=f"{symbol} Price Statistics", color=color)
            embed.set_thumbnail(url=icon_url)
            
            embed.add_field(name="💰 Price", value=f"**${Formatter.format_price(price)}**", inline=True)
            embed.add_field(name=f"{arrow} 24h Change", value=f"**{change_percent:.2f}%**", inline=True)
            embed.add_field(name="📊 24h Volume", value=f"${Formatter.format_large_number(volume)}", inline=False)
            embed.add_field(name="High", value=f"${Formatter.format_price(high)}", inline=True)
            embed.add_field(name="Low", value=f"${Formatter.format_price(low)}", inline=True)
            embed.set_footer(text="BenssHelpTools • Data by Binance")
            
            await ctx.send(embed=embed)
            
        except Exception as e:
            await ctx.send(f"❌ An error occurred: {str(e)}")

async def setup(bot):
    await bot.add_cog(Price(bot))
