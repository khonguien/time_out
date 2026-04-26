import discord
from discord.ext import commands
import datetime
import os # Added this

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Fix: Initialize as a Dictionary
# If you want to pre-block someone, give them a far-future date
far_future = datetime.datetime(2030, 1, 1)
blocked_users = {
    902230731567276112: far_future,
    725168237016252507: far_future,
    909830608623120457: far_future,
    902230731567276112: far_futute,
    901746258404839454: far_future
}

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name}')
    print('System is ready to block multiple targets.')
    print('------')

@bot.command()
async def block(ctx, member: discord.Member, minutes: int):
    expiry_time = datetime.datetime.now() + datetime.timedelta(minutes=minutes)
    
    # This now works because blocked_users is a dictionary
    blocked_users[member.id] = expiry_time
    
    await ctx.send(f"Target locked: {member.display_name}. Messages will be deleted until {expiry_time.strftime('%H:%M:%S')}.")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    # Check if the sender is in our blacklist
    if message.author.id in blocked_users:
        expiry_time = blocked_users[message.author.id]
        
        # Check if the block period is still active
        if datetime.datetime.now() < expiry_time:
            try:
                await message.delete()
            except discord.Forbidden:
                print(f"Permission error: Cannot delete message from {message.author.name}.")
            return
        else:
            # Clean up: Remove user from blacklist if time is up
            del blocked_users[message.author.id]

    await bot.process_commands(message)

# Note: Only keep keep_alive() if you have the function defined elsewhere in your project
# keep_alive() 

token = os.getenv('BOT_TOKEN')
if token:
    bot.run(token)
else:
    print("Error: No token found. Check your environment variables.")