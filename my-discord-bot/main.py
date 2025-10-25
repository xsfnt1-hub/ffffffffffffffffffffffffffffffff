import os
import asyncio
import logging
from dotenv import load_dotenv

import discord
from discord.ext import commands

# تحميل التوكن من ملف .env
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN غير موجود في ملف .env")

# إعداد الصلاحيات (Intents)
intents = discord.Intents.default()
intents.message_content = True

# تهيئة البوت
bot = commands.Bot(command_prefix="!", intents=intents)

# إعداد اللوج
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler("bot.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

@bot.event
async def on_ready():
    logging.info(f"تم تسجيل الدخول كـ {bot.user} (ID: {bot.user.id})")
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="online 24/7"
        )
    )

@bot.command()
async def ping(ctx: commands.Context):
    """يرد بسرعة الاتصال."""
    await ctx.send(f"Pong! {round(bot.latency * 1000)}ms")

@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return
    if message.content.strip().lower() == "مرحبا":
        await message.channel.send("هلا! ✨")
    await bot.process_commands(message)

async def start_bot():
    while True:
        try:
            await bot.start(TOKEN, reconnect=True)
        except Exception:
            logging.exception("البوت توقّف بسبب خطأ — سيُعاد تشغيله بعد 10 ثوانٍ…")
            await asyncio.sleep(10)

if __name__ == "__main__":
    try:
        asyncio.run(start_bot())
    except KeyboardInterrupt:
        logging.info("تم إيقاف البوت يدوياً")
