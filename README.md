# discord.py 2.x Bot Template

Production-ready boilerplate Discord-бота на **discord.py 2.4+** с cogs, slash-командами, SQLite и Docker.

## Что внутри

- discord.py 2.4+, slash commands через `app_commands`.
- Cogs архитектура (легко добавлять модули).
- aiosqlite для per-guild настроек.
- Docker + docker-compose.
- GitHub Actions CI (lint + smoke test).
- Railway/Fly.io ready.

## Структура

```
src/
  bot.py                 # entrypoint
  config.py
  db.py
  cogs/
    __init__.py
    ping.py              # /ping
    info.py              # /serverinfo /userinfo
    moderation.py        # /kick /ban (пример с permissions)
    settings.py          # /setprefix
.env.example
Dockerfile
docker-compose.yml
pyproject.toml
README.md
```

## Quickstart

```bash
git clone https://github.com/setmpp/discordpy-bot-template my-bot
cd my-bot
cp .env.example .env
# Заполни .env: DISCORD_TOKEN=...

python -m venv .venv
.venv\Scripts\activate
pip install -e .
python -m src.bot
```

## Включить нужные intents

В Discord Developer Portal → Bot → **Privileged Gateway Intents**:
- ✅ MESSAGE CONTENT INTENT
- ✅ SERVER MEMBERS INTENT (для on_member_join)

## Добавить новый cog

```python
# src/cogs/mycog.py
import discord
from discord import app_commands
from discord.ext import commands

class MyCog(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="hello", description="Say hi")
    async def hello(self, interaction: discord.Interaction) -> None:
        await interaction.response.send_message("Hi!")

async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(MyCog(bot))
```

В `bot.py`:
```python
COGS = ["cogs.ping", "cogs.info", "cogs.mycog"]
```

## Деплой Railway

```bash
railway init
railway variables set DISCORD_TOKEN=...
railway up
```

## Лицензия

[MIT](LICENSE)
