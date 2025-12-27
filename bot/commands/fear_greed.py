import discord
from discord.ext import commands
import requests
from datetime import datetime

class FearGreed(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="fg")
    async def fear_greed(self, ctx):
        """
        Get the current Crypto Fear & Greed Index.
        """
        try:
            response = requests.get("https://api.alternative.me/fng/")
            data = response.json()
            
            item = data['data'][0]
            value = int(item['value'])
            classification = item['value_classification']
            
            # Determine color
            if value >= 75: color = 0x00ff00 # Extreme Greed
            elif value >= 50: color = 0xadff2f # Greed
            elif value >= 25: color = 0xffa500 # Fear
            else: color = 0xff0000 # Extreme Fear
            
            embed = discord.Embed(title="😨 Crypto Fear & Greed Index", color=color)
            embed.add_field(name="Value", value=f"**{value}**", inline=True)
            embed.add_field(name="Sentiment", value=f"**{classification}**", inline=True)
            embed.set_footer(text="Data provided by alternative.me")
            
            await ctx.send(embed=embed)
            
        except Exception as e:
            await ctx.send(f"❌ Error fetching Fear & Greed Index: {e}")

async def setup(bot):
    await bot.add_cog(FearGreed(bot))
