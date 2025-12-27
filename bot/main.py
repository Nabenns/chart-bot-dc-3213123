import discord
from discord.ext import commands
import os
import asyncio
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

# Bot setup
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents, help_command=None)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} ({bot.user.id})')
    print('------')
    await bot.change_presence(activity=discord.Game(name="!chart <symbol>"))



async def load_extensions():
    await bot.load_extension('bot.commands.chart')
    await bot.load_extension('bot.commands.price')
    await bot.load_extension('bot.commands.help')
    await bot.load_extension('bot.commands.fear_greed')
    await bot.load_extension('bot.commands.top')

async def main():
    if not TOKEN:
        print("Error: DISCORD_TOKEN not found in .env")
        return

    async with bot:
        await load_extensions()
        await bot.start(TOKEN)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
