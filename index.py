import discord
from server import start_health_server
from config import DISCORD_TOKEN, ALLOWED_USER_ID
from commands import route

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    import minefort
    minefort.client = client

@client.event
async def on_message(message: discord.Message):
    if message.author.bot or not message.content.startswith("!"):
        return
    if ALLOWED_USER_ID and str(message.author.id) != ALLOWED_USER_ID:
        await message.channel.send("⛔ Not authorized.")
        return
    try:
        result = await route(message.content.strip().lower(), message)
        await message.channel.send(result.message)
    except Exception as e:
        await message.channel.send(f"❌ {e}")

if __name__ == "__main__":
    start_health_server()
    try:
        client.run(DISCORD_TOKEN)
    except KeyboardInterrupt:
        print("\nBot stopped.")
        import os; os._exit(0)   