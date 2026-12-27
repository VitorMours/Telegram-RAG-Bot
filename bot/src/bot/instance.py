import httpx
from aiogram import Bot, Dispatcher
from aiogram.types import Update 
from .handlers import messages
from .handlers import commands
from .config import get_settings 
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode


settings = get_settings()

class BotApplication:
    def __init__(self) -> None:
        self.bot = Bot(token=settings.bot_token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
        self.api_url = settings.api_url
        self.dp = Dispatcher()
        self.dp.include_routers(messages.router, commands.router)

    async def run(self) -> None:
        async with httpx.AsyncClient(base_url=self.api_url, timeout=120) as api:
            await self.dp.start_polling(self.bot, api=api)
