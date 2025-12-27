import discord
from discord.ext import commands
from bot.services.binance_client import BinanceClient

class Top(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="top")
    async def top(self, ctx):
        """
        Show Top 5 Gainers and Losers (USDT pairs) in the last 24h.
        """
        status_msg = await ctx.send("🔄 Fetching market data...")
        
        try:
            tickers = BinanceClient.get_24hr_ticker()
            
            if not tickers:
                await status_msg.edit(content="❌ Could not fetch market data.")
                return

            # Filter for USDT pairs only and exclude leveraged tokens (UP/DOWN)
            usdt_pairs = [
                t for t in tickers 
                if t['symbol'].endswith('USDT') 
                and 'UPUSDT' not in t['symbol'] 
                and 'DOWNUSDT' not in t['symbol']
            ]
            
            # Sort by price change percent
            sorted_pairs = sorted(usdt_pairs, key=lambda x: float(x['priceChangePercent']), reverse=True)
            
            top_gainers = sorted_pairs[:5]
            top_losers = sorted_pairs[-5:]
            
            embed = discord.Embed(title="📊 Market Movers (24h)", color=0xF3BA2F)
            
            gainers_text = ""
            for i, t in enumerate(top_gainers):
                symbol = t['symbol'].replace('USDT', '')
                price = float(t['lastPrice'])
                change = float(t['priceChangePercent'])
                gainers_text += f"**{i+1}. {symbol}**: ${price} (+{change:.2f}%)\n"
                
            losers_text = ""
            for i, t in enumerate(reversed(top_losers)):
                symbol = t['symbol'].replace('USDT', '')
                price = float(t['lastPrice'])
                change = float(t['priceChangePercent'])
                losers_text += f"**{i+1}. {symbol}**: ${price} ({change:.2f}%)\n"
            
            embed.add_field(name="🚀 Top Gainers", value=gainers_text, inline=True)
            embed.add_field(name="📉 Top Losers", value=losers_text, inline=True)
            embed.set_footer(text="BenssHelpTools • Data by Binance")
            
            await status_msg.delete()
            await ctx.send(embed=embed)
            
        except Exception as e:
            await status_msg.edit(content=f"❌ An error occurred: {str(e)}")

async def setup(bot):
    await bot.add_cog(Top(bot))
