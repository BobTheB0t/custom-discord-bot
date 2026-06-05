import discord
from discord.ext import commands

# Replace 'YOUR_BOT_TOKEN' with your actual bot token
TOKEN = 'YOUR_BOT_TOKEN'

# Create a bot instance with a command prefix
bot = commands.Bot(command_prefix='!')

# Event: When the bot is ready and connected to Discord
@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} ({bot.user.id})')

# Command: Ping command to check if the bot is online
@bot.command(name='ping')
async def ping(ctx):
    await ctx.send('Pong!')

# Command: Greet a user
@bot.command(name='greet')
async def greet(ctx, user: discord.Member = None):
    if user is None:
        await ctx.send(f'Hello, {ctx.author.mention}!')
    else:
        await ctx.send(f'Hello, {user.mention}!')

# Command: Clear messages in the current channel
@bot.command(name='clear')
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int):
    await ctx.channel.purge(limit=amount + 1)
    await ctx.send(f'Cleared {amount} messages.', delete_after=5)

# Error handling for commands
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send('You don\'t have permission to use this command.')
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send('Please provide all required arguments.')
    else:
        await ctx.send(f'An error occurred: {error}')

# Run the bot with the provided token
bot.run(TOKEN)