
import discord
from discord.ext import commands
from bot_logic import gen_pass


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Hemos iniciado sesión como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')
    
@bot.command()
async def chiste(ctx):
    await ctx.send(f'Que le dijo un techo a otro techo? Techo de menos!')
    
@bot.command()
async def dato(ctx):
    await ctx.send(f'Mido 1.77 cm y peso 85 kg, soy un bot creado por un humano, no tengo sentimientos ni emociones, pero puedo ayudarte en lo que necesites!')


@bot.command()
async def pasw(ctx):
    await ctx.send(gen_pass(10))
       

bot.run("MTU0MjI4NDk1NTMzMjI1MTg1OA.GaYPIh.UcNMw5n4k8jbv5kXbi2QpHZ2H1oEDlqJbvTGAk")
