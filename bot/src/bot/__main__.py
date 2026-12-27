import asyncio
import logging

from .instance import BotApplication


async def main() -> None:
    logging.basicConfig(level=logging.INFO)
    await BotApplication().run()


if __name__ == "__main__":
    asyncio.run(main())
