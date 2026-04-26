import discord
from discord.ext import commands
import datetime
from flask import Flask
from threading import Thread

# --- WEB SERVER FOR RENDER ---
app = Flask('')

@app.route('/')
def home():
    return "Bot is running!"

def run_web():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run_web)
    t.start()

# --- DISCORD BOT LOGIC ---
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Configuration: Replace with the specific User ID you want to target
TARGET_USER_ID = 902230731567276112

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} (ID: {bot.user.id})')
    print('------')

@bot.event
async def on_message(message):
    # Ignore messages from the bot itself
    if message.author == bot.user:
        return

    # Automatically delete messages from the specific target user
    if message.author.id == TARGET_USER_ID:
        try:
            await message.delete()
        except discord.Forbidden:
            print(f"Error: Missing permissions to delete message from {message.author}")
        return # Ensure the target cannot trigger any commands

    # Process commands for all other users
    await bot.process_commands(message)

@bot.command()
async def ping(ctx):
    # A simple command to check if the bot is responsive
    await ctx.send('Pong!')

# Start the web server and the bot
keep_alive()
bot.run('MTQ5Nzg5NDYyMTg1MjczMzUxMA.Gkpp3k.YRnxu419pXlLo_IBFrfG9e7Xcdv3g11Qotl6Tg')