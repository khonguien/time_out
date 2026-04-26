import os
import discord
from discord.ext import commands
import datetime
from flask import Flask
from threading import Thread

app = Flask('')

@app.route('/')
def home():
    return "Bot is running"

def run_web():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run_web)
    t.start()

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

TARGET_USER_ID = 902230731567276112
blocking_end_time = None

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name}')

@bot.event
async def on_message(message):
    global blocking_end_time

    if message.author == bot.user:
        return

    if message.author.id == TARGET_USER_ID:
        if blocking_end_time and datetime.datetime.now() < blocking_end_time:
            try:
                await message.delete()
            except:
                pass
        return

    await bot.process_commands(message)

@bot.command()
async def start(ctx, minutes: int = 5):
    global blocking_end_time
    blocking_end_time = datetime.datetime.now() + datetime.timedelta(minutes=minutes)
    await ctx.send(f"✅ Đã bật chặn ID {TARGET_USER_ID} trong {minutes} phút.")

@bot.command()
async def stop(ctx):
    global blocking_end_time
    blocking_end_time = None
    await ctx.send("⏹️ Đã tắt chặn thủ công.")

@bot.command()
async def status(ctx):
    global blocking_end_time
    if blocking_end_time and datetime.datetime.now() < blocking_end_time:
        remaining = (blocking_end_time - datetime.datetime.now()).seconds // 60
        await ctx.send(f"Trạng thái: Đang chặn (Còn {remaining} phút).")
    else:
        await ctx.send("Trạng thái: Đang tắt.")

keep_alive()
token = os.getenv('BOT_TOKEN')
bot.run(token)
# bot.run('MTQ5Nzg5NDYyMTg1MjczMzUxMA.Gkpp3k.YRnxu419pXlLo_IBFrfG9e7Xcdv3g11Qotl6Tg')