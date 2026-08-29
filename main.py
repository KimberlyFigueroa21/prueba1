import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def latency(ctx):
    ms = round(bot.latency * 1000)
    await ctx.send(f'latencia: {ms}')

@bot.command()
async def dm(ctx):
    dm_chanel = await bot.create_dm(ctx.author)
    await dm_chanel.send("shhh este es un mensaje solo para ti")
    

bot.run("Tu clave")
