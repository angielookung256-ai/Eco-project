import discord
from discord.ext import commands
import os

from models.clasificador import detect_basura

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="$", intents=intents)


@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")


@bot.command()
async def hello(ctx):
    await ctx.send("Hola, soy tu bot de reciclaje.")


@bot.command()
async def clasificar(ctx):

    if len(ctx.message.attachments) == 0:
        await ctx.send(
            "Por favor, envia una imagen junto con $clasificar."
        )
        return

    imagen = ctx.message.attachments[0]

    image_path = "imagen.jpg"

    await imagen.save(image_path)

    try:

        clase, confianza = detect_basura(
            path_image=image_path,
            path_model="keras_Model.h5",
            path_labels="labels.txt"
        )

        await ctx.send(
            f"Tipo de basura: {clase}"
            f"\nConfianza: {confianza * 100:.2f}%"
        )

    except Exception as error:

        print(error)

        await ctx.send(
            "Hubo un error al clasificar la imagen."
        )

    finally:

        if os.path.exists(image_path):
            os.remove(image_path)


bot.run("token")