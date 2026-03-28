import discord
from discord.ext import commands
from discord import app_commands
import os
from dotenv import load_dotenv 

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")


class Bot(commands.Bot):
    def __init__(self):
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)
    
    async def setup_hook(self):
        await self.tree.sync()
    
    async def on_ready(self):
        print(f"Logged on as {self.user} !")
    

#setting up intentions for the bot
intents =  discord.Intents.default()
intents.message_content = True
bot = Bot(command_prefix="!", intents=intents)


if __name__ == "__main__": 
    bot = Bot()
    bot.run(TOKEN)
