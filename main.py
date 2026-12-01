import os
import random
import discord
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command()
async def roulette(ctx):
    number = random.randint(0, 36)
    await ctx.send(f"🎡 ルーレットの結果は **{number}** です！")

@bot.event
async def on_ready():
    print(f"ログインしました: {bot.user}")

bot.run(TOKEN)

