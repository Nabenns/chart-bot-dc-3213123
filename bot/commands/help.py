import discord
from discord.ext import commands

class Help(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="help")
    async def help_command(self, ctx):
        """
        List available commands.
        """
        embed = discord.Embed(title="BenssHelpTools Commands", color=0x3498db)
        
        embed.add_field(
            name="!chart <SYMBOL> <TF>", 
            value="Generate a candlestick chart.\nExample: `!chart BTC 15m`\nSupported TFs: 1m, 3m, 5m, 15m, 30m, 1h, 4h, 1d, 1w", 
            inline=False
        )
        embed.add_field(
            name="!price <SYMBOL>", 
            value="Get current price.\nExample: `!price ETH`", 
            inline=False
        )
        embed.add_field(
            name="!help", 
            value="Show this message.", 
            inline=False
        )
        
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Help(bot))
