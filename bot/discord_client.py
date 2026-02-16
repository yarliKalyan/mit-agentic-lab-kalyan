import discord
from discord.ext import commands

class DiscordClient(commands.Bot):
    def __init__(self, command_prefix, intents, message_handler):
        super().__init__(command_prefix=command_prefix, intents=intents)
        self.message_handler = message_handler

    async def on_ready(self):
        print(f'Logged in as {self.user}')

    async def on_message(self, message):
        if message.author == self.user:
            return
        #await self.message_handler.handle_message(message)
        #await self.process_commands(message)
        if message.content.startswith('!'):
            await self.process_commands(message)
        else:
            await self.message_handler.handle_message(message)

