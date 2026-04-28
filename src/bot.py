import asyncio
import logging
from pathlib import Path

import discord
from discord.ext import commands

from src.config import settings
from src.db import Db


COGS = ["src.cogs.ping", "src.cogs.info", "src.cogs.moderation", "src.cogs.settings"]


class Bot(commands.Bot):
    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        super().__init__(command_prefix="!", intents=intents)
        self.db = Db(settings.db_path)

    async def setup_hook(self) -> None:
        Path(settings.db_path).parent.mkdir(parents=True, exist_ok=True)
        await self.db.init()
        for cog in COGS:
            await self.load_extension(cog)
        synced = await self.tree.sync()
        logging.info("synced %d slash commands", len(synced))

    async def on_ready(self) -> None:
        logging.info("logged in as %s", self.user)


async def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    bot = Bot()
    try:
        await bot.start(settings.discord_token)
    finally:
        await bot.db.close()


if __name__ == "__main__":
    asyncio.run(main())
