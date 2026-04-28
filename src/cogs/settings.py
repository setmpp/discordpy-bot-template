import discord
from discord import app_commands
from discord.ext import commands


class Settings(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="ping-settings", description="Placeholder for guild settings")
    @app_commands.default_permissions(manage_guild=True)
    async def settings(self, interaction: discord.Interaction) -> None:
        await interaction.response.send_message(
            "Здесь будут настройки сервера. Расширь под свой проект.",
            ephemeral=True,
        )


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Settings(bot))
