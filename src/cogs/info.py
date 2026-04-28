import discord
from discord import app_commands
from discord.ext import commands


class Info(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="serverinfo", description="Server statistics")
    async def serverinfo(self, interaction: discord.Interaction) -> None:
        guild = interaction.guild
        if guild is None:
            await interaction.response.send_message("Только на сервере", ephemeral=True)
            return
        embed = discord.Embed(title=guild.name, color=discord.Color.blurple())
        embed.add_field(name="Members", value=guild.member_count or 0)
        embed.add_field(name="Channels", value=len(guild.channels))
        embed.add_field(name="Created", value=guild.created_at.strftime("%Y-%m-%d"))
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="userinfo", description="User information")
    async def userinfo(
        self,
        interaction: discord.Interaction,
        user: discord.Member | None = None,
    ) -> None:
        target = user or interaction.user
        embed = discord.Embed(title=str(target), color=discord.Color.green())
        embed.add_field(name="ID", value=target.id)
        if isinstance(target, discord.Member) and target.joined_at:
            embed.add_field(name="Joined", value=target.joined_at.strftime("%Y-%m-%d"))
        if target.avatar:
            embed.set_thumbnail(url=target.avatar.url)
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Info(bot))
