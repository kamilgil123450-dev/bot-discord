import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'Zalogowano jako {bot.user}')

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.channel.name != "legitki":
        return

    if message.content.startswith("+rep"):
        embed = discord.Embed(
            title="✅ holosshop × JAK NAPISAĆ LEGIT CHECKA?",
            color=discord.Color.green()
        )

        embed.add_field(
            name="📄 Wzór:",
            value="`+rep @użytkownik [ilość]x [produkt] [kwota] PLN [metoda płatności]`",
            inline=False
        )

        embed.add_field(
            name="💡 Przykład:",
            value="`+rep @beta_7650 3x Titan Holo 12 PLN BLIK`",
            inline=False
        )

        await message.channel.send(embed=embed)

    await bot.process_commands(message)

bot.run(os.getenv("MTQ4MzU0NDYxNjk1MDAzODYzNw.GmLutM.jhzLdp7DesTkXfSjxeJlEeZ5XzHMsEIswPgz7c"))
