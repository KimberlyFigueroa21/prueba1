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
async def ping(ctx):
    ms = round(bot.latency * 1000) #0.075 * 1000 = 75
    await ctx.send(f"¡Pong! Mi latencia es de {ms}ms.")

@bot.command()
async def message(ctx):
    dm_channel = await bot.create_dm(ctx.author)
    await dm_channel.send("¡Shhh! Este es un mensaje privado solo para ti.")

bot.run("Tu clave")
