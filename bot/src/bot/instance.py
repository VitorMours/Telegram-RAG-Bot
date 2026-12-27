import httpx
from aiogram import Bot, Dispatcher
from aiogram.types import Update 
from .handlers.messages import router
from .config import get_settings 

settings = get_settings()

class BotApplication:
    def __init__(self) -> None:
        self.bot = Bot(token=settings.bot_token)
        self.api_url = settings.api_url
        self.dp = Dispatcher()
        self.dp.include_router(router)

    async def run(self) -> None:
        async with httpx.AsyncClient(base_url=self.api_url, timeout=120) as api:
            await self.dp.start_polling(self.bot, api=api)
