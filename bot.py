import discord
from discord.ext import commands, tasks
import os
from dotenv import load_dotenv
from summarizer import summarize
from database import get_last_message_id, set_last_message_id

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
RP_CHANNEL_ID = int(os.getenv("RP_CHANNEL_ID"))
SUMMARY_CHANNEL_ID = int(os.getenv("SUMMARY_CHANNEL_ID"))

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    print("Bot is ready!")
    daily_summary.start()  # start the scheduled task

# Daily summary task
@tasks.loop(seconds=60)
async def daily_summary():
    rp_channel = bot.get_channel(RP_CHANNEL_ID)
    summary_channel = bot.get_channel(SUMMARY_CHANNEL_ID)

    last_id = get_last_message_id()
    messages = []

    async for msg in rp_channel.history(after=discord.Object(id=last_id), limit=None):
        if not msg.author.bot:
            messages.append(f"{msg.author.display_name}: {msg.content}")

    if not messages:
        await summary_channel.send("No new messages to summarize today.")
        return

    raw_text = "\n".join(messages)
    summary = summarize(raw_text)

    await summary_channel.send(f"**📜 Daily Session Summary**\n{summary}")

    # Update last message ID
    set_last_message_id(messages[-1].split(":")[0] and msg.id)

bot.run(TOKEN)
