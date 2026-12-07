import discord
from discord.ext import commands
import os, random, requests

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f' Bot conectado como {bot.user}')


consejos = [
    "Ten un tacho o caja exclusiva para los residuos reciclables (papel, cartón, vidrio, plástico y metal) y otro para la basura común",
    "Enjuaga ligeramente los tarros, latas y botellas antes de reciclarlos para quitarles restos de comida o líquidos y evitar malos olores.",
    "Aplasta las botellas de plástico y desarma las cajas de cartón; así ocuparán menos espacio y podrás almacenar más cantidad",
    "Prefiere llevar bolsas de tela al mercado y usa tomatodos o botellas reutilizables en lugar de comprar envases descartables",
    "Puntos Verdes o programas de reciclaje municipal de tu zona para llevar tus residuos periódicamente.",
    "Recicla lo mas que puedas",
    "Ten tachos diferentes para cada tipo de basura",
]


plastico = [
    "Usa bolsas reutilizables, canastas o mochilas cada vez que vayas a comprar.",
    "Elige frutas, verduras y legumbres sin envoltorios, usando tus propias mallas o bolsas de tela fina.",
    "Rechaza los productos que tengan capas de plástico innecesarias.",
    "Rellena tu propia botella con agua de casa para no comprar bebidas en botellas descartables",
    "Pide tus bebidas sin pajita y lleva cubiertos de metal si vas a comer fuera.",
    
]

vidrio = [
    "Retira los restos de comida o líquido y deja secar los frascos y botellas.",
    "Separa las tapas de plástico o metal, ya que se reciclan por separado si es posible.",
    "Coloca el vidrio limpio junto con cartón, papel o plástico en el contenedor o bolsa de reciclaje designada.",
    "Recoge los pedazos grandes con pinzas o guantes gruesos, nunca con las manos desnudas.",
]

organico = [
    "Separa los restos de comida de otros tipos de residuos.",
    "Retira envases, bolsas, cubiertos u otros materiales que no sean orgánicos.",
    "Coloca los residuos orgánicos en el contenedor destinado para este tipo de desechos.",
    "Puedes usar los residuos orgánicos para hacer compost si tienes un lugar adecuado."
]

metal = [
    "Retira los restos de comida o líquido de las latas y envases metálicos.",
    "Enjuaga los objetos metálicos y déjalos secar antes de reciclarlos.",
    "Separa el metal de otros materiales como plástico, papel o cartón cuando sea posible.",
    "Coloca las latas y otros objetos metálicos en el contenedor de reciclaje correspondiente."
]

carton = [
    "Retira restos de comida, líquidos, cinta adhesiva y otros materiales del cartón.",
    "Aplana las cajas para ocupar menos espacio.",
    "Mantén el cartón seco, ya que el cartón mojado puede ser más difícil de reciclar.",
    "Coloca el cartón limpio y seco en el contenedor o bolsa de reciclaje designada."
]

tutoriales = [
    "https://youtu.be/YgES1DyjeGs?si=FVQayF-_6j26gHGi",
    "https://youtu.be/0i99_Lkvjm0?si=iiiyoEUb9QdVQLap",
    "https://youtu.be/0hRmAeqQTB8?si=4z3YE0n-mlfrf7wp",
    "https://youtu.be/RwMcWAxRdV0?si=RKDVN_ILYQbyUGVg",
]


@bot.command()
async def consejo(ctx):
    await ctx.send(random.choice(consejos))

@bot.command()
async def plastico(ctx):
    await ctx.send(random.choice(plastico))

@bot.command()
async def vidrio(ctx):
    await ctx.send(random.choice(vidrio))

@bot.command()
async def organico(ctx):
    await ctx.send(random.choice(organico))

@bot.command()
async def metal(ctx):
    await ctx.send(random.choice(metal))

@bot.command()
async def carton(ctx):
    await ctx.send(random.choice(carton))

@bot.command()
async def tutorial(ctx):
    await ctx.send(f"📌 Tutorial recomendado:\n{random.choice(tutoriales)}")


bot.run("token")